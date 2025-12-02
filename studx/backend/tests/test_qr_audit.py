from app.services import qr, audit


def test_qr_signature_roundtrip():
    payload = qr.build_qr_data("1", "S1", "H1", "S-001")
    assert qr.verify_qr(payload)
    payload["sig"] = "tampered"
    assert not qr.verify_qr(payload)


def test_attendance_classification():
    records = [
        {"qr_status": True, "manual_status": True},
        {"qr_status": True, "manual_status": False},
        {"qr_status": False, "manual_status": True},
        {"qr_status": False, "manual_status": False},
    ]
    classified = audit.classify_attendance(records)
    statuses = [r["classification"] for r in classified]
    assert statuses == ["OK", "QR_ONLY", "MANUAL_ONLY", "ABSENT"]
    summary = audit.summarize(classified)
    assert summary["OK"] == 1
    assert summary["ABSENT"] == 1
