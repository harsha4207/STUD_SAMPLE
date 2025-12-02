from fastapi import APIRouter, Depends, HTTPException

from app.api import deps, admin

router = APIRouter()


@router.get("/hall-ticket/{exam_id}/{student_id}")
def get_hall_ticket(exam_id: str, student_id: str, user: deps.DemoUser = Depends(deps.get_student_user)):
    seating = admin.SEATING_CACHE.get(exam_id, [])
    match = next((s for s in seating if str(s.get("student_id")) == str(student_id)), None)
    if not match:
        raise HTTPException(status_code=404, detail="Ticket not found")
    return {
        "pdf_url": match.get("hall_ticket_pdf"),
        "qr": match.get("qr"),
        "student": match.get("name"),
    }
