# Smart Campus Assistant

An AI-powered chat assistant that helps students get information about their campus — lecturers, exam schedules, office locations, and technical issues.

---

## Architecture

```
smart-campus-assistant/
├── backend/                  # Python / FastAPI service
│   ├── main.py               # App entry point, CORS setup
│   ├── routes.py             # POST /ask, GET /health
│   ├── ai.py                 # All Claude API calls (classify + generate)
│   ├── prompts.py            # System prompts (v1, v2) and intent categories
│   ├── models.py             # Pydantic request/response schemas
│   ├── config.py             # Anthropic client initialisation
│   ├── database.py           # SQLite helpers (load_lecturers, load_exams, load_faqs)
│   ├── mock_data.py          # Seed data inserted into campus.db on startup
│   ├── campus.db             # SQLite database (auto-created)
│   ├── logs/ai.log           # Request / response log (auto-created)
│   └── tests/
│       ├── test_ai.py        # Unit tests for classify_intent & generate_answer
│       ├── test_prompts.py   # Unit tests for prompt strings and categories
│       └── test_routes.py    # Integration tests for FastAPI endpoints
├── frontend/
│   ├── index.html            # Chat UI (vanilla JS, no build step)
│   └── style.css
├── docs/
│   ├── SRS.docx              # System requirements specification
│   └── test_report.md        # AI experiment report (10 Q&A, prompt comparison, failures)
├── Dockerfile                # Backend image
├── docker-compose.yml        # Runs backend + frontend together
└── README.md
```

### Request flow

```
Browser (index.html)
       │  POST /ask  { question, prompt_version }
       ▼
FastAPI (routes.py)
       │  1. Validate input
       │  2. classify_intent()  → one fast Claude call → category string
       │  3. generate_answer()  → streaming Claude call → answer text
       ▼
Claude API (claude-haiku-4-5)
       │
       ▼
AskResponse { question, intent, answer, is_fallback, response_time_seconds }
       │
       ▼
Browser — renders bubble with intent badge, time badge, fallback badge
```

---

## Installation & Running

### Requirements

- Python 3.10+
- An [Anthropic API key](https://console.anthropic.com/)

### 1. Clone / open the project

```bash
cd smart-campus-assistant
```

### 2. Create a virtual environment and install dependencies

```bash
cd backend
python -m venv venv
# Windows:
venv\Scripts\activate
# macOS / Linux:
source venv/bin/activate

pip install fastapi uvicorn anthropic python-dotenv pydantic pytest httpx
```

### 3. Set environment variables

Create `backend/.env`:

```
ANTHROPIC_API_KEY=sk-ant-...
```

> The key is read by `config.py` via `python-dotenv`. It is never hard-coded in the source.

### 4. Start the backend

```bash
# inside backend/ with venv active
uvicorn main:app --reload
```

Server runs at **http://127.0.0.1:8000**

### 5. Open the frontend

Open `frontend/index.html` directly in a browser (no build step needed).

---

## Running with Docker

### Build and start everything

```bash
docker-compose up --build
```

- Backend: http://localhost:8000
- Frontend: http://localhost:8080

Set your API key in `docker-compose.yml` under `environment`, or pass it at runtime:

```bash
ANTHROPIC_API_KEY=sk-ant-... docker-compose up --build
```

---

## Running Tests

```bash
cd backend
python -m pytest tests/ -v
```

Expected output: **31 passed**

```
tests/test_ai.py        10 tests  — classify_intent, generate_answer (Claude mocked)
tests/test_prompts.py    9 tests  — prompt strings and intent categories
tests/test_routes.py    12 tests  — FastAPI endpoints (AI mocked)
```

---

## Environment Variables

| Variable | Required | Description |
|---|---|---|
| `ANTHROPIC_API_KEY` | Yes | Your Claude API key from console.anthropic.com |

---

## API Reference

### `POST /ask`

Request:
```json
{
  "question": "When is the Algorithms exam?",
  "prompt_version": "v1"
}
```

`prompt_version`: `"v1"` (structured, default) or `"v2"` (minimal, exam dates only)

Response:
```json
{
  "question": "When is the Algorithms exam?",
  "intent": "exam_info",
  "answer": "The Algorithms final exam is on April 17, 2026 at 09:00 in Hall 3.",
  "is_fallback": false,
  "response_time_seconds": 1.62
}
```

### `GET /health`

Returns `{"status": "ok"}` — use this to verify the server is running.

---

## Intent Categories

The assistant classifies every question into one of six categories:

| Category | Example question |
|---|---|
| `lecturer_info` | "What are Dr. Cohen's office hours?" |
| `exam_info` | "When is the Algorithms exam?" |
| `general_info` | "What are the library hours?" |
| `office_location` | "Where is the CS department?" |
| `course_staff` | "Who teaches Database Systems?" |
| `technical_issue` | "The WiFi isn't working" |

---

## Fallback Mechanism

When Claude cannot answer from the provided campus data, it responds with `FALLBACK:`.
`ai.py` detects this prefix and returns a standard message with `is_fallback: true`:

> *"I'm not sure I have the right information for that. I can help you with lecturer info, exam schedules, office locations, course staff, technical issues, and general campus questions."*

---

## Logs

All requests and responses are written to `backend/logs/ai.log`:

```
2026-03-11 14:32:01  INTENT   question='When is the exam?' intent='exam_info'
2026-03-11 14:32:02  TIMING   response_time=1.62s
2026-03-11 14:32:02  RESULT   fallback=False
```
