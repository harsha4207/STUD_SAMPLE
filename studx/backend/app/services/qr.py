import hmac
import json
from hashlib import sha256
from time import time

from app.core.config import get_settings

settings = get_settings()


def sign_payload(exam_id: str, student_id: str, hall_id: str, seat_no: str) -> str:
    message = f"{exam_id}:{student_id}:{hall_id}:{seat_no}".encode()
    return hmac.new(settings.seating_secret.encode(), message, sha256).hexdigest()


def build_qr_data(exam_id: str, student_id: str, hall_id: str, seat_no: str) -> dict:
    return {
        "exam_id": exam_id,
        "student_id": student_id,
        "hall_id": hall_id,
        "seat_no": seat_no,
        "ts": int(time()),
        "sig": sign_payload(exam_id, student_id, hall_id, seat_no),
    }


def verify_qr(payload: dict) -> bool:
    required = {"exam_id", "student_id", "hall_id", "seat_no", "sig"}
    if not required.issubset(set(payload)):
        return False
    expected = sign_payload(
        str(payload["exam_id"]),
        str(payload["student_id"]),
        str(payload["hall_id"]),
        str(payload["seat_no"]),
    )
    return hmac.compare_digest(expected, payload.get("sig", ""))


def serialize_qr(payload: dict) -> str:
    return json.dumps(payload)
