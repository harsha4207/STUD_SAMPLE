from pathlib import Path
from typing import List, Dict

from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

from app.core.config import get_settings

settings = get_settings()


def _write_lines(c: canvas.Canvas, lines: List[str]) -> None:
    width, height = A4
    y = height - 80
    for line in lines:
        c.drawString(72, y, line)
        y -= 20
        if y < 72:
            c.showPage()
            y = height - 80


def _write_table(c: canvas.Canvas, rows: List[Dict[str, str]]) -> None:
    width, height = A4
    y = height - 160
    headers = ["Student", "Hall", "Seat", "Status"]
    c.drawString(72, height - 120, "Attendance Summary")
    for header in headers:
        c.drawString(72 + headers.index(header) * 110, y, header)
    y -= 20
    for row in rows:
        c.drawString(72, y, row.get("student", "-"))
        c.drawString(182, y, row.get("hall", "-"))
        c.drawString(292, y, row.get("seat", "-"))
        c.drawString(402, y, row.get("status", "-"))
        y -= 18
        if y < 72:
            c.showPage()
            y = height - 160


def create_hall_ticket_pdf(student: dict, exam: dict) -> str:
    file_path = Path(settings.pdf_storage_path) / f"hall_ticket_{student['student_id']}.pdf"
    c = canvas.Canvas(str(file_path), pagesize=A4)
    lines = [
        f"Hall Ticket - {exam['name']}",
        f"Student: {student['name']} ({student['student_id']})",
        f"Department: {student['dept']}",
        f"Hall: {student['hall_id']} Seat: {student['seat_no']}",
        f"QR: {student['qr']}"
    ]
    _write_lines(c, lines)
    c.save()
    return str(file_path)


def create_audit_pdf(exam_name: str, summary_rows: List[Dict[str, str]]) -> str:
    file_path = Path(settings.pdf_storage_path) / f"audit_{exam_name}.pdf"
    c = canvas.Canvas(str(file_path), pagesize=A4)
    c.drawString(72, 780, f"Attendance Audit - {exam_name}")
    _write_table(c, summary_rows)
    c.save()
    return str(file_path)
