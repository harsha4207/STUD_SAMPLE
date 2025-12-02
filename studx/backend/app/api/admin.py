import csv
from io import StringIO
from typing import List

from fastapi import APIRouter, Depends, File, Form, HTTPException, UploadFile
from pydantic import BaseModel

from app.api import deps
from app.services import seating as seating_service
from app.services import pdf_service, qr, audit as audit_service, invitations

router = APIRouter()

EXAMS: dict[str, dict] = {}
SEATING_CACHE: dict[str, List[dict]] = {}
ATTENDANCE: dict[str, List[dict]] = {}
EXAM_COUNTER = 1


class ExamCreate(BaseModel):
    name: str
    description: str | None = None
    halls: List[str] = ["H1", "H2"]


class ExamResponse(BaseModel):
    exam_id: str
    name: str
    halls: List[str]


@router.post("/create-exam", response_model=ExamResponse)
def create_exam(payload: ExamCreate, _: deps.DemoUser = Depends(deps.get_admin_user)):
    global EXAM_COUNTER
    exam_id = str(EXAM_COUNTER)
    EXAM_COUNTER += 1
    EXAMS[exam_id] = payload.model_dump()
    EXAMS[exam_id]["id"] = exam_id
    return ExamResponse(exam_id=exam_id, name=payload.name, halls=payload.halls)


def _read_csv(upload: UploadFile) -> List[dict]:
    content = upload.file.read().decode()
    upload.file.close()
    reader = csv.DictReader(StringIO(content))
    return list(reader)


@router.post("/generate-seating")
async def generate_seating(
    exam_id: str = Form(...),
    halls: str = Form("H1,H2"),
    dept_a: UploadFile | None = File(None),
    dept_b: UploadFile | None = File(None),
    dept_a_json: str | None = Form(None),
    dept_b_json: str | None = Form(None),
    _: deps.DemoUser = Depends(deps.get_admin_user),
):
    if exam_id not in EXAMS:
        raise HTTPException(status_code=404, detail="Exam not found")
    if dept_a is not None:
        rows_a = seating_service.build_from_csv(_read_csv(dept_a))
    elif dept_a_json:
        import json

        rows_a = seating_service.build_from_csv(json.loads(dept_a_json))
    else:
        raise HTTPException(status_code=400, detail="Dept A list missing")

    if dept_b is not None:
        rows_b = seating_service.build_from_csv(_read_csv(dept_b))
    elif dept_b_json:
        import json

        rows_b = seating_service.build_from_csv(json.loads(dept_b_json))
    else:
        raise HTTPException(status_code=400, detail="Dept B list missing")
    seating = seating_service.interleave_seating(rows_a, rows_b)
    seating = seating_service.assign_halls(seating, halls.split(","))
    for student in seating:
        student["qr"] = qr.build_qr_data(exam_id, student["student_id"], student["hall_id"], student["seat_no"])
        student["hall_ticket_pdf"] = pdf_service.create_hall_ticket_pdf(student, {"name": EXAMS[exam_id]["name"]})
    SEATING_CACHE[exam_id] = seating
    ATTENDANCE.setdefault(exam_id, [])
    return {"count": len(seating), "exam_id": exam_id, "pdfs": [s["hall_ticket_pdf"] for s in seating[:3]]}


@router.get("/invigilator-suggestions")
def invigilator_suggestions(exam_id: str, _: deps.DemoUser = Depends(deps.get_admin_user)):
    sample_faculty = [
        {"name": "Prof. Rao", "past_duties": 1, "reliability": 4.8},
        {"name": "Prof. Iyer", "past_duties": 4, "reliability": 4.5},
        {"name": "Prof. Singh", "past_duties": 0, "reliability": 4.2},
    ]
    ranked = invitations.rank_invigilators(sample_faculty, exam_id)
    return {"exam_id": exam_id, "invigilators": ranked}


@router.post("/generate-audit/{exam_id}")
def generate_audit(exam_id: str, _: deps.DemoUser = Depends(deps.get_admin_user)):
    if exam_id not in ATTENDANCE:
        raise HTTPException(status_code=404, detail="Exam not found")
    enriched = audit_service.classify_attendance(ATTENDANCE[exam_id])
    summary_pdf = pdf_service.create_audit_pdf(EXAMS.get(exam_id, {}).get("name", exam_id), [
        {
            "student": rec.get("student_id", "-"),
            "hall": rec.get("hall_id", "-"),
            "seat": rec.get("seat_no", "-"),
            "status": rec.get("classification", "ABSENT"),
        }
        for rec in enriched
    ])
    return {"exam_id": exam_id, "audit_url": summary_pdf, "stats": audit_service.summarize(enriched)}


# Helper to share attendance cache with faculty router

def record_attendance(exam_id: str, record: dict) -> None:
    ATTENDANCE.setdefault(exam_id, [])
    ATTENDANCE[exam_id].append(record)
