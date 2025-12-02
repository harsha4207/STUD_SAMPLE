from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel

from app.api import deps, admin
from app.services import qr as qr_service

router = APIRouter()


class QrPayload(BaseModel):
    exam_id: str
    student_id: str
    hall_id: str
    seat_no: str
    ts: int
    sig: str


class ManualAttendance(BaseModel):
    exam_id: str
    student_id: str
    hall_id: str
    seat_no: str
    reason: str | None = None


@router.post("/qr-scan")
def qr_scan(payload: QrPayload, user: deps.DemoUser = Depends(deps.get_faculty_user)):
    if not qr_service.verify_qr(payload.model_dump()):
        raise HTTPException(status_code=400, detail="Invalid signature")
    admin.record_attendance(
        payload.exam_id,
        {
            "student_id": payload.student_id,
            "hall_id": payload.hall_id,
            "seat_no": payload.seat_no,
            "qr_status": True,
            "manual_status": False,
            "faculty": user.full_name,
        },
    )
    return {"status": "accepted"}


@router.post("/manual-attendance")
def manual_attendance(payload: ManualAttendance, user: deps.DemoUser = Depends(deps.get_faculty_user)):
    admin.record_attendance(
        payload.exam_id,
        {
            "student_id": payload.student_id,
            "hall_id": payload.hall_id,
            "seat_no": payload.seat_no,
            "qr_status": False,
            "manual_status": True,
            "notes": payload.reason,
            "faculty": user.full_name,
        },
    )
    return {"status": "recorded"}
