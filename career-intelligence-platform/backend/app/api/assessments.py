import os
import json
import uuid
from typing import List, Dict, Any, Optional
from fastapi import APIRouter, Depends, HTTPException, status, UploadFile, File, Form
from sqlalchemy.orm import Session
from app.core.config import settings
from app.core.database import get_db
from app.core.deps import get_current_active_student
from app.core.audit import log_audit_event
from app.models.models import Assessment, AssessmentAttempt, StudentProfile, AssessmentProctoringRecord
from app.schemas.schemas import AssessmentListOut, AssessmentStartOut, AssessmentSubmitRequest, AssessmentResultOut
from app.services.assessment_service import assessment_service
from app.services.recommendation_service import recommendation_service

router = APIRouter(prefix="/assessments", tags=["Skill Assessments"])

@router.get("", response_model=List[AssessmentListOut])
def list_assessments(db: Session = Depends(get_db)):
    assessments = db.query(Assessment).filter(Assessment.is_active == True).all()
    return assessments

@router.get("/{id}")
def get_assessment_details(id: int, db: Session = Depends(get_db)):
    ass = db.query(Assessment).filter(Assessment.id == id).first()
    if not ass:
        raise HTTPException(status_code=404, detail="Assessment not found")
    return {
        "id": ass.id,
        "title": ass.title,
        "category": ass.category,
        "description": ass.description,
        "time_limit_minutes": ass.time_limit_minutes,
        "total_questions": len(ass.questions),
        "passing_percentage": ass.passing_percentage
    }

@router.post("/{id}/start")
def start_assessment(
    id: int,
    profile: StudentProfile = Depends(get_current_active_student),
    db: Session = Depends(get_db)
):
    try:
        data = assessment_service.start_assessment(db, id, profile)
        return data
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.post("/{attempt_id}/submit", response_model=AssessmentResultOut)
def submit_assessment(
    attempt_id: int,
    req: AssessmentSubmitRequest,
    profile: StudentProfile = Depends(get_current_active_student),
    db: Session = Depends(get_db)
):
    try:
        answers_dict = [{"question_id": a.question_id, "selected_options": a.selected_options} for a in req.answers]
        result = assessment_service.submit_assessment(
            db=db,
            attempt_id=attempt_id,
            answers=answers_dict,
            time_spent_seconds=req.time_spent_seconds,
            profile=profile
        )
        # Recalculate recommendations after new test submission
        recommendation_service.compute_student_recommendations(db, profile)
        return result
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/history/my-attempts")
def get_assessment_history(
    profile: StudentProfile = Depends(get_current_active_student),
    db: Session = Depends(get_db)
):
    attempts = db.query(AssessmentAttempt).filter(
        AssessmentAttempt.profile_id == profile.id
    ).order_by(AssessmentAttempt.completed_at.desc()).all()

    return [
        {
            "id": a.id,
            "assessment_id": a.assessment_id,
            "title": a.assessment.title if a.assessment else "Assessment",
            "category": a.assessment.category if a.assessment else "General",
            "score": a.score,
            "total_marks": a.total_marks,
            "percentage": a.percentage,
            "accuracy": a.accuracy,
            "status": a.status,
            "time_spent_seconds": a.time_spent_seconds,
            "completed_at": a.completed_at,
            "skill_scores": a.skill_scores or {}
        } for a in attempts
    ]


@router.post("/{attempt_id}/proctoring")
async def upload_proctoring_recording(
    attempt_id: int,
    camera_active: bool = Form(True),
    mic_active: bool = Form(True),
    duration_seconds: int = Form(0),
    tab_switch_count: int = Form(0),
    events_json: str = Form("[]"),
    recording: Optional[UploadFile] = File(None),
    profile: StudentProfile = Depends(get_current_active_student),
    db: Session = Depends(get_db)
):
    """Stores camera+mic proctoring media and telemetry privately. Only administrators can inspect or view recordings."""
    attempt = db.query(AssessmentAttempt).filter(
        AssessmentAttempt.id == attempt_id,
        AssessmentAttempt.profile_id == profile.id
    ).first()
    if not attempt:
        raise HTTPException(status_code=404, detail="Assessment attempt not found")

    try:
        parsed_events = json.loads(events_json) if events_json else []
    except Exception:
        parsed_events = []

    saved_filename = None
    saved_path = None
    mime_type = "video/webm"
    file_size = 0

    if recording is not None:
        raw_bytes = await recording.read()
        if len(raw_bytes) > 50 * 1024 * 1024:
            raise HTTPException(status_code=400, detail="Proctoring media exceeds 50MB limit.")
        ext = "webm"
        if recording.filename and "." in recording.filename:
            cand_ext = recording.filename.rsplit(".", 1)[-1].lower()
            if cand_ext in ("webm", "mp4", "ogg"):
                ext = cand_ext
        saved_filename = f"proctor_attempt_{attempt_id}_{uuid.uuid4().hex[:8]}.{ext}"
        saved_path = os.path.join(settings.PROCTORING_DIR, saved_filename)
        with open(saved_path, "wb") as f:
            f.write(raw_bytes)
        mime_type = recording.content_type or f"video/{ext}"
        file_size = len(raw_bytes)

    record = AssessmentProctoringRecord(
        attempt_id=attempt.id,
        profile_id=profile.id,
        recording_filename=saved_filename,
        recording_path=saved_path,
        mime_type=mime_type,
        file_size_bytes=file_size,
        duration_seconds=duration_seconds,
        camera_active=camera_active,
        mic_active=mic_active,
        tab_switch_count=tab_switch_count,
        events_json=parsed_events
    )
    db.add(record)
    db.commit()

    log_audit_event(
        db,
        "PROCTORING_SESSION_RECORDED",
        profile.user_id,
        "SUCCESS",
        "127.0.0.1",
        {"attempt_id": attempt_id, "camera_active": camera_active, "mic_active": mic_active, "file_size": file_size}
    )

    return {"status": "recorded", "attempt_id": attempt_id}
