# STUDX (EduNexus AI)

STUDX is an end-to-end examination operations platform that combines a FastAPI backend, Expo mobile app, Postgres, and n8n automation to orchestrate seating, QR attendance, audit reporting, and AI-driven study support.

## Repo Layout

```
studx/
├─ backend/          # FastAPI app, Alembic, pytest
├─ mobile/           # Expo React Native application
├─ n8n_workflows/    # Automation JSON exports
├─ docs/             # Judge-facing collateral
├─ infra/            # SQL bootstrap + seeds
├─ data/             # Sample CSV inputs
├─ assets/           # Demo PDFs & PPT
└─ devops files      # docker-compose, Makefile, CI
```

## Prerequisites

- Docker + Docker Compose v2
- Node 18 + pnpm or npm (Expo CLI)
- Python 3.11+
- Make

Copy `.env.example` (inline in this README) into `backend/.env` or environment variables:

```
DATABASE_URL=postgresql+psycopg2://studx:studx@db:5432/studx
JWT_SECRET=super-secret-key
JWT_REFRESH_SECRET=super-refresh-key
N8N_BASE_URL=http://n8n:5678
LEARN_AGENT_FALLBACK="Review the official STUDX_FULL_DOC for more context."
PDF_STORAGE_PATH=/tmp/studx_pdfs
SEATING_SECRET=dept-hmac-secret
```

## Running Locally (Docker)

```
make up          # starts postgres, backend, n8n
make seed        # loads CSV sample data
make test        # runs pytest for backend logic
make down        # stop and clean containers
```

Backend listens on `http://localhost:8000`. n8n UI lives at `http://localhost:5678`.

## Mobile App

1. `cd mobile && npm install`
2. Create `mobile/.env` with `EXPO_PUBLIC_API_URL=http://localhost:8000`
3. `npx expo start --tunnel`
4. Use Expo Go or an emulator to open the QR.

The app persists JWTs in SecureStore, auto-refreshes on `401`, and exposes role-specific stacks:
- **Admin**: seating generator, exam creation, PDF viewer, audit kicks
- **Faculty**: duty dashboard, QR scanner, manual override
- **Student**: hall ticket viewer, LearnAgentX mind map

## API Surface

| Method | URL | Description |
|--------|-----|-------------|
| POST | `/auth/login` | Username/password login |
| POST | `/auth/refresh` | Refresh JWT via refresh token |
| POST | `/admin/create-exam` | Create exam metadata |
| POST | `/admin/generate-seating` | Upload CSVs and receive allocation |
| GET  | `/admin/invigilator-suggestions` | Ranked invigilators for exam |
| POST | `/admin/generate-audit/{exam_id}` | Produce attendance audit PDF |
| GET  | `/student/hall-ticket/{exam_id}/{student_id}` | Signed hall ticket PDF URL |
| POST | `/faculty/qr-scan` | Submit QR payload |
| POST | `/faculty/manual-attendance` | Manual override |
| POST | `/learnagentx/generate` | Strict JSON learning summary |

Swagger UI: `http://localhost:8000/docs`

## Demo Checklist

- [ ] Seed database (`make seed`)
- [ ] Generate seating from `data/deptA.csv` + `deptB.csv`
- [ ] Display generated PDF inside Admin mobile flow
- [ ] Scan QR using Faculty dashboard (use `data/demo_qr.json` or app)
- [ ] Run `POST /admin/generate-audit/{exam_id}` and download PDF
- [ ] Showcase LearnAgentX mind map + MCQ cards referencing `STUDX_FULL_DOC`
- [ ] Walk through PPT at `assets/ppt/EduNexusAI_Final.pptx`

## Testing

```
cd backend
pip install -r requirements.txt
pytest
```

Tests cover the seating algorithm interleave logic and QR/audit classification edge cases.

## Deployment Notes

- Build backend container with `docker compose build backend`
- Configure Expo EAS build profiles pointing to `EXPO_PUBLIC_API_URL`
- Import n8n JSON workflows through the UI (`n8n_workflows/*.json`)
- Attach S3-compatible bucket for PDF persistence (the code defaults to local `/tmp`)

Refer to `docs/STUDX_SUMMARY.md` (citation: STUDX_FULL_DOC) for a condensed architecture brief and `docs/demo_script.md` for the live demo flow.
