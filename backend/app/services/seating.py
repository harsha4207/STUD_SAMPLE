from collections.abc import Iterable
from typing import List, Dict


def interleave_seating(dept_a: Iterable[dict], dept_b: Iterable[dict]) -> List[dict]:
    """Interleave students from dept A and B while preserving order."""
    result: List[dict] = []
    iter_a = list(dept_a)
    iter_b = list(dept_b)
    idx_a = 0
    idx_b = 0
    while idx_a < len(iter_a) or idx_b < len(iter_b):
        if idx_a < len(iter_a):
            result.append({**iter_a[idx_a], "source": "A"})
            idx_a += 1
        if idx_b < len(iter_b):
            result.append({**iter_b[idx_b], "source": "B"})
            idx_b += 1
    return result


def assign_halls(seating: List[dict], halls: List[str]) -> List[dict]:
    if not halls:
        halls = ["HALL-1"]
    enriched: List[dict] = []
    for idx, student in enumerate(seating):
        hall = halls[idx % len(halls)]
        seat_no = f"S-{idx + 1:03d}"
        enriched.append({**student, "hall_id": hall, "seat_no": seat_no})
    return enriched


def build_from_csv(rows: List[Dict[str, str]]) -> List[dict]:
    cleaned = []
    for row in rows:
        cleaned.append(
            {
                "student_id": row.get("student_id") or row.get("id"),
                "name": row.get("name") or row.get("full_name"),
                "dept": row.get("dept") or row.get("department"),
            }
        )
    return cleaned
