import os
import uuid
from typing import List, Dict, Any
from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from sqlalchemy.orm import Session
from app.core.config import settings
from app.core.database import get_db
from app.core.deps import get_current_active_student
from app.models.models import (
    StudentProfile, AcademicRecord, Resume, ResumeExtractedData,
    Skill, StudentSkill, StudentProject, StudentCertification, Notification
)
from app.schemas.schemas import ResumeAnalysisOut, AcceptExtractedSkillsRequest
from app.vision.resume_intelligence import resume_engine
from app.services.recommendation_service import recommendation_service
from app.services.job_matching_service import job_matching_service

router = APIRouter(prefix="/resume", tags=["Resume & Document Vision Intelligence"])


def _recompute_completeness(profile: StudentProfile):
    completeness = 20.0
    if profile.phone or profile.location:
        completeness += 10.0
    if profile.academic_record and (profile.academic_record.degree or profile.academic_record.college):
        completeness += 20.0
    if len(profile.skills) >= 4:
        completeness += 25.0
    elif len(profile.skills) >= 1:
        completeness += 15.0
    if len(profile.projects) >= 1:
        completeness += 15.0
    if len(profile.certifications) >= 1:
        completeness += 10.0
    profile.profile_completeness = min(100.0, completeness)


@router.post("/upload", response_model=ResumeAnalysisOut)
async def upload_and_analyze_resume(
    file: UploadFile = File(...),
    profile: StudentProfile = Depends(get_current_active_student),
    db: Session = Depends(get_db)
):
    ext = file.filename.split(".")[-1].lower() if "." in file.filename else ""
    if ext not in settings.ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail=f"Unsupported file type '.{ext}'. Supported formats: PDF, JPG, JPEG, PNG."
        )

    safe_filename = f"{uuid.uuid4()}_{file.filename.replace(' ', '_')}"
    file_path = os.path.join(settings.UPLOAD_DIR, safe_filename)

    with open(file_path, "wb") as buffer:
        content = await file.read()
        if len(content) > settings.MAX_UPLOAD_SIZE_MB * 1024 * 1024:
            raise HTTPException(status_code=400, detail="File exceeds maximum size limit of 10MB.")
        buffer.write(content)

    # 1. Extract & parse resume content
    extracted_text = resume_engine.extract_text(file_path, ext)
    existing_skills = [ss.skill.name for ss in profile.skills if ss.skill]
    analysis = resume_engine.parse_resume_content(extracted_text, existing_skills)

    # 2. Persist Resume & ExtractedData records
    resume_record = Resume(
        profile_id=profile.id,
        filename=file.filename,
        file_path=file_path,
        file_type=ext,
        file_size=len(content)
    )
    db.add(resume_record)
    db.commit()
    db.refresh(resume_record)

    extracted_record = ResumeExtractedData(
        resume_id=resume_record.id,
        extracted_name=analysis["extracted_name"],
        extracted_email=analysis["extracted_email"],
        extracted_phone=analysis["extracted_phone"],
        extracted_education=analysis["extracted_education"],
        extracted_skills=[
            {"skill_name": s["skill_name"], "category": s["category"], "in_profile": True}
            for s in analysis["extracted_skills"]
        ],
        extracted_projects=analysis["extracted_projects"],
        extracted_certifications=analysis["extracted_certifications"],
        extracted_experience=analysis["extracted_experience"],
        completeness_score=analysis["completeness_score"],
        ats_keyword_match={"coverage": analysis["ats_keyword_coverage"]},
        raw_text=extracted_text[:4000]
    )
    db.add(extracted_record)

    # 3. Auto-generate profile metadata, skills, academics, projects, certifications from uploaded resume
    if analysis["extracted_name"] and profile.user and profile.user.full_name in ("", "Student", "Test Scholar"):
        profile.user.full_name = analysis["extracted_name"]
    if analysis["extracted_phone"] and not profile.phone:
        profile.phone = analysis["extracted_phone"]
    if analysis.get("extracted_city"):
        if not profile.location:
            profile.location = analysis["extracted_city"]
        if not profile.preferred_location:
            profile.preferred_location = analysis["extracted_city"]

    if analysis["extracted_education"] or analysis.get("extracted_college") or analysis.get("extracted_cgpa"):
        acad = profile.academic_record
        if not acad:
            acad = AcademicRecord(profile_id=profile.id)
            db.add(acad)
        if analysis.get("extracted_college") and not acad.college:
            acad.college = analysis["extracted_college"]
        if analysis["extracted_education"] and not acad.degree:
            acad.degree = analysis["extracted_education"][0]
        if analysis.get("extracted_cgpa") and not acad.cgpa:
            acad.cgpa = analysis["extracted_cgpa"]
        if analysis.get("extracted_graduation_year") and not acad.graduation_year:
            acad.graduation_year = analysis["extracted_graduation_year"]

    # Sync extracted skills automatically into StudentSkill
    synced_count = 0
    for s_item in analysis["extracted_skills"]:
        s_name = s_item["skill_name"]
        s_cat = s_item["category"]
        est_score = float(s_item.get("estimated_score", 74.0))
        prof_level = "Advanced" if est_score >= 80 else "Intermediate"

        skill_obj = db.query(Skill).filter(Skill.name.ilike(s_name.strip())).first()
        if not skill_obj:
            skill_obj = Skill(name=s_name.strip(), category=s_cat)
            db.add(skill_obj)
            db.commit()
            db.refresh(skill_obj)

        existing_ss = db.query(StudentSkill).filter(
            StudentSkill.profile_id == profile.id,
            StudentSkill.skill_id == skill_obj.id
        ).first()

        if existing_ss:
            existing_ss.proficiency_score = max(existing_ss.proficiency_score, est_score)
            existing_ss.proficiency_level = "Advanced" if existing_ss.proficiency_score >= 80 else existing_ss.proficiency_level
        else:
            db.add(StudentSkill(
                profile_id=profile.id,
                skill_id=skill_obj.id,
                proficiency_score=est_score,
                proficiency_level=prof_level,
                evidence_source={"source": "resume_upload", "resume_id": resume_record.id}
            ))
            synced_count += 1

    # Auto-add extracted projects
    existing_proj_titles = {p.title.lower() for p in profile.projects}
    for proj_line in analysis["extracted_projects"]:
        title = proj_line[:120]
        if title.lower() not in existing_proj_titles:
            db.add(StudentProject(
                profile_id=profile.id,
                title=title,
                description=proj_line,
                technologies=[s["skill_name"] for s in analysis["extracted_skills"][:5]]
            ))
            existing_proj_titles.add(title.lower())

    # Auto-add extracted certifications
    existing_certs = {c.name.lower() for c in profile.certifications}
    for cert_line in analysis["extracted_certifications"]:
        if cert_line.lower() not in existing_certs:
            db.add(StudentCertification(
                profile_id=profile.id,
                name=cert_line[:180],
                issuer="Verified from Resume"
            ))
            existing_certs.add(cert_line.lower())

    profile.points = (profile.points or 0) + 100
    profile.streak_days = max(profile.streak_days or 0, 1)
    db.commit()
    db.refresh(profile)
    _recompute_completeness(profile)
    db.commit()

    # 4. Generate AI Career Recommendations & Skill Gaps
    recommendation_service.compute_student_recommendations(db, profile)

    # 5. Derive & set Job Preferences directly from the resume's skills
    prefs = job_matching_service.derive_job_preferences(db, profile)
    if prefs.get("recommended_roles"):
        profile.desired_job_role = prefs["recommended_roles"][0]
    if prefs.get("suggested_industries"):
        profile.preferred_industry = prefs["suggested_industries"][0]
    if not profile.preferred_location:
        profile.preferred_location = prefs.get("preferred_location") or "Bengaluru"
    if not profile.job_preference:
        profile.job_preference = "Hybrid"

    db.add(Notification(
        user_id=profile.user_id,
        title="Resume Analyzed & Job Preferences Generated",
        message=f"Extracted {len(analysis['extracted_skills'])} skills from {file.filename}. Target role set to {profile.desired_job_role or 'matched roles'} with ₹ LPA openings ready.",
        notification_type="success"
    ))
    db.commit()

    return {
        "resume_id": resume_record.id,
        "filename": file.filename,
        "completeness_score": analysis["completeness_score"],
        "extracted_name": analysis["extracted_name"],
        "extracted_email": analysis["extracted_email"],
        "extracted_phone": analysis["extracted_phone"],
        "extracted_education": analysis["extracted_education"],
        "extracted_skills": [
            {"skill_name": s["skill_name"], "category": s["category"], "in_profile": True}
            for s in analysis["extracted_skills"]
        ],
        "missing_recommended_skills": analysis["missing_recommended_skills"],
        "extracted_projects": analysis["extracted_projects"],
        "extracted_certifications": analysis["extracted_certifications"],
        "extracted_experience": analysis["extracted_experience"],
        "ats_keyword_coverage": analysis["ats_keyword_coverage"],
        "suggested_improvements": analysis["suggested_improvements"],
        "auto_synced_skills_count": synced_count,
        "generated_target_role": profile.desired_job_role
    }


@router.get("/latest", response_model=ResumeAnalysisOut)
def get_latest_resume_analysis(
    profile: StudentProfile = Depends(get_current_active_student),
    db: Session = Depends(get_db)
):
    res = db.query(Resume).filter(Resume.profile_id == profile.id).order_by(Resume.id.desc()).first()
    if not res or not res.extracted_data:
        raise HTTPException(status_code=404, detail="No resume uploaded yet.")

    data = res.extracted_data
    return {
        "resume_id": res.id,
        "filename": res.filename,
        "completeness_score": data.completeness_score,
        "extracted_name": data.extracted_name,
        "extracted_email": data.extracted_email,
        "extracted_phone": data.extracted_phone,
        "extracted_education": data.extracted_education or [],
        "extracted_skills": data.extracted_skills or [],
        "missing_recommended_skills": ["System Design", "Docker", "AWS"],
        "extracted_projects": data.extracted_projects or [],
        "extracted_certifications": data.extracted_certifications or [],
        "extracted_experience": data.extracted_experience or [],
        "ats_keyword_coverage": data.ats_keyword_match.get("coverage", 75.0) if data.ats_keyword_match else 75.0,
        "suggested_improvements": [
            "Quantify project achievements with measurable metrics (e.g. 'Improved API latency by 35%')",
            "Ensure technical skills align with target career keywords"
        ],
        "auto_synced_skills_count": len(data.extracted_skills or []),
        "generated_target_role": profile.desired_job_role
    }


@router.post("/accept-skills")
def accept_extracted_skills(
    req: AcceptExtractedSkillsRequest,
    profile: StudentProfile = Depends(get_current_active_student),
    db: Session = Depends(get_db)
):
    added_count = 0
    for s_name in req.skills:
        skill_obj = db.query(Skill).filter(Skill.name.ilike(s_name.strip())).first()
        if not skill_obj:
            skill_obj = Skill(name=s_name.strip().title(), category="Technical")
            db.add(skill_obj)
            db.commit()
            db.refresh(skill_obj)

        existing_ss = db.query(StudentSkill).filter(
            StudentSkill.profile_id == profile.id,
            StudentSkill.skill_id == skill_obj.id
        ).first()

        if not existing_ss:
            db.add(StudentSkill(
                profile_id=profile.id,
                skill_id=skill_obj.id,
                proficiency_score=74.0,
                proficiency_level="Intermediate",
                evidence_source={"source": "resume_ocr_extraction"}
            ))
            added_count += 1

    db.commit()
    db.refresh(profile)
    _recompute_completeness(profile)
    recommendation_service.compute_student_recommendations(db, profile)
    prefs = job_matching_service.derive_job_preferences(db, profile)
    if prefs.get("recommended_roles") and not profile.desired_job_role:
        profile.desired_job_role = prefs["recommended_roles"][0]
    db.commit()

    return {"message": f"Successfully imported {added_count} skills and updated your job recommendations."}
