from typing import Optional
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.deps import get_current_active_student
from app.models.models import StudentProfile, CareerRole
from app.services.job_matching_service import job_matching_service, get_official_apply_links, REAL_WORLD_JOBS

router = APIRouter(prefix="/jobs", tags=["Skill-Matched Jobs & Preferences"])


@router.get("/recommended")
def get_skill_matched_jobs(
    search: Optional[str] = Query(None),
    location: Optional[str] = Query(None),
    work_mode: Optional[str] = Query(None),
    min_match: float = Query(0.0),
    profile: StudentProfile = Depends(get_current_active_student),
    db: Session = Depends(get_db)
):
    """Returns real-world job opportunities scored and ranked by the student's actual verified skills & preferences."""
    result = job_matching_service.get_recommended_jobs(
        db=db,
        profile=profile,
        search=search,
        location=location,
        work_mode=work_mode,
        min_match=min_match
    )
    prefs = job_matching_service.derive_job_preferences(db, profile)
    return {
        "preferences": prefs,
        **result
    }


@router.get("/preferences")
def get_skill_derived_preferences(
    profile: StudentProfile = Depends(get_current_active_student),
    db: Session = Depends(get_db)
):
    """Returns skill-driven job preferences inferred from verified student skills."""
    return job_matching_service.derive_job_preferences(db, profile)


@router.post("/preferences/sync")
def sync_preferences_from_skills(
    profile: StudentProfile = Depends(get_current_active_student),
    db: Session = Depends(get_db)
):
    """Auto-updates the student's desired role & preferred industry based on their highest verified skills."""
    prefs = job_matching_service.derive_job_preferences(db, profile)
    if prefs["recommended_roles"]:
        profile.desired_job_role = prefs["recommended_roles"][0]
    if prefs["suggested_industries"]:
        profile.preferred_industry = prefs["suggested_industries"][0]
    if not profile.preferred_location:
        profile.preferred_location = prefs["preferred_location"]
    if not profile.job_preference:
        profile.job_preference = "Full-Time"
    db.commit()
    db.refresh(profile)
    return {
        "message": f"Job preferences updated from your skills: target role set to '{profile.desired_job_role}'.",
        "preferences": job_matching_service.derive_job_preferences(db, profile)
    }


@router.get("/for-career/{career_id}")
def get_jobs_for_career(career_id: int, db: Session = Depends(get_db)):
    """Returns live openings and official career portal links for a specific career role."""
    career = db.query(CareerRole).filter(CareerRole.id == career_id).first()
    if not career:
        raise HTTPException(status_code=404, detail="Career role not found")

    matching = [j for j in REAL_WORLD_JOBS if j["career_category"].lower() == career.title.lower()]
    if not matching:
        matching = [j for j in REAL_WORLD_JOBS if any(w in j["title"].lower() for w in career.title.lower().split())][:3]

    return {
        "career_id": career.id,
        "career_title": career.title,
        "salary_inr": career.average_salary,
        "jobs": matching,
        "official_portals": get_official_apply_links(career.title)
    }


@router.get("/public")
def list_public_jobs():
    """Public preview of verified career opportunities for the landing page."""
    return REAL_WORLD_JOBS[:6]
