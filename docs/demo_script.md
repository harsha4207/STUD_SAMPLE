# STUDX Demo Script

## Slide 1 – Title
- Presenter intro, mission statement "EduNexus AI – STUDX".
- Cite STUDX_FULL_DOC as source of requirements.

## Slide 2 – Problem & Vision
- Describe manual exam ops pain.
- Transition to automation pillars (SeatingAgentX, QR audit, LearnAgentX).

## Slide 3 – Architecture Walkthrough
- Show docker-compose stack (backend + Postgres + n8n + Expo).
- Mention GitHub Actions CI + Makefile targets.

## Slide 4 – Admin Journey
1. `make up` to boot stack.
2. Login via Expo app (admin credentials from seeds).
3. Upload Dept A/B CSV to generate seating → open hall ticket PDF.

## Slide 5 – Faculty Journey
1. Switch to Faculty tab.
2. Scan QR (use sample hall ticket) → show HMAC validation.
3. Trigger manual override to demonstrate dual logging.

## Slide 6 – Audit & AI
- Run `/admin/generate-audit/{exam_id}` → download PDF summary.
- Invoke LearnAgentX, highlight strict JSON mind map/MCQ cards.

## Slide 7 – Close & CTA
- Summarize KPIs (setup time, audit accuracy, AI adoption).
- Invite judges to review n8n workflows + PPT `assets/ppt/EduNexusAI_Final.pptx`.

### Live Command Reference
```
make up
make seed
make test
curl -X POST http://localhost:8000/learnagentx/generate -d '{"prompt":"Explain seating"}'
```

### Demo Tips
- Keep Expo client mirrored on big screen.
- Use fallback LearnAgentX response if LLM unreachable.
- Reiterate compliance with STUDX_FULL_DOC throughout narrative.
