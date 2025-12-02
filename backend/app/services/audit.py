from collections import Counter
from typing import List, Dict

CLASSIFICATIONS = ["OK", "QR_ONLY", "MANUAL_ONLY", "ABSENT"]


def classify_attendance(records: List[dict]) -> List[dict]:
    results = []
    for record in records:
        qr = record.get("qr_status", False)
        manual = record.get("manual_status", False)
        if qr and manual:
            classification = "OK"
        elif qr and not manual:
            classification = "QR_ONLY"
        elif manual and not qr:
            classification = "MANUAL_ONLY"
        else:
            classification = "ABSENT"
        results.append({**record, "classification": classification})
    return results


def summarize(records: List[dict]) -> Dict[str, int]:
    counts = Counter([r.get("classification", "ABSENT") for r in records])
    return {k: counts.get(k, 0) for k in CLASSIFICATIONS}
