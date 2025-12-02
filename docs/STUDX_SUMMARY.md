# STUDX Architecture Summary

_Reference: **STUDX_FULL_DOC**_

## Platform Pillars
- **Operational Intelligence**: FastAPI orchestrates exams, seating, QR attendance, and audit PDFs with deterministic algorithms derived from STUDX_FULL_DOC specs.
- **Augmented Faculty**: Expo mobile client delivers role-specific dashboards, QR scanning, and hall ticket viewing for admins, faculty, and students.
- **Automation Mesh**: n8n workflows (SeatingAgentX, InvigilatorAgentX, NotificationAgent, AttendanceAuditAgent, LearnAgentX) bridge AI reasoning with backend webhooks.

## Data Model Highlights
- `User` (roles: admin/faculty/student)
- `Exam` (schedule, halls, departments, seating hash)
- `Student` (dept, hall ticket metadata, QR secret)
- `AttendanceRecord` (qr_status, manual_status, audit_flags)

## Critical Flows
1. **Seating Generation**
   - Upload Dept A/B CSVs → backend interleaves lists per STUDX_FULL_DOC seating spec.
   - Persisted seating hash ensures auditability.
   - PDF hall tickets generated via `pdf_service` (ReportLab) + QR signatures via HMAC.

2. **QR Signing & Verification**
   - Payload: `{ exam_id, student_id, hall_id, seat_no, ts, sig }`
   - Signature: `HMAC_SHA256(SEATING_SECRET, "exam_id:student_id:hall_id:seat_no")`
   - Faculty scanner validates signature + freshness window before recording.

3. **Attendance Audit Engine**
   - Compares QR records vs manual overrides.
   - Classifies as `OK`, `QR_ONLY`, `MANUAL_ONLY`, `ABSENT`.
   - Generates PDF summary with aggregate stats for controllers.

4. **LearnAgentX**
   - Strict JSON schema:
     ```json
     {
       "summary_50": "...",
       "key_points": [],
       "expected_questions": [],
       "micro_mcq": {"question": "", "options": [], "answer": ""},
       "eli5": "..."
     }
     ```
   - n8n workflow enforces schema validation and retries twice before fallback text referencing STUDX_FULL_DOC.

## Deployment Blueprint
- `docker-compose` launches Postgres, backend (Uvicorn), and n8n.
- Expo mobile app uses `.env` driven `EXPO_PUBLIC_API_URL` and SecureStore for tokens.
- GitHub Actions pipeline lint/tests Docker image.
- Seed scripts + `infra/init_db.sql` bootstrap demo data for Dept A/B and faculty rosters.

## Demo Talking Points
- Emphasize AI + automation alignment with official STUDX requirements.
- Highlight audit trail (JWT claims, QR signatures, PDF artifacts).
- Showcase LearnAgentX mind map for rapid revision built directly from STUDX_FULL_DOC insights.
- Close with PPT (`assets/ppt/EduNexusAI_Final.pptx`) describing outcomes + next steps.
