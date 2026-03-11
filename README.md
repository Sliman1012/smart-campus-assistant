# 🎓 Smart Campus Assistant

> An AI-powered campus information chatbot built with FastAPI and Claude AI.
> סייען קמפוס חכם מבוסס בינה מלאכותית, בנוי עם FastAPI ו-Claude AI.

---

## 📋 Description | תיאור

Smart Campus Assistant is a REST API that answers student questions about campus life — lecturers, exams, office locations, and more.

The system classifies the student's intent, queries a local SQLite database, and generates a context-aware answer using Anthropic's Claude AI model.

**סייען הקמפוס החכם** הוא API שעונה על שאלות סטודנטים — מרצים, מבחנים, מיקומי משרדים ועוד. המערכת מסווגת את כוונת הסטודנט, שולפת נתונים ממסד נתונים מקומי, ומייצרת תשובה חכמה באמצעות מודל Claude AI.

---

## 🏗️ Architecture | ארכיטקטורה

```
smart-campus-assistant/
├── frontend/
│   ├── index.html          # Chat UI (HTML + JS)
│   └── style.css           # Styles
├── backend/
│   ├── main.py             # FastAPI app entry point
│   ├── routes.py           # HTTP endpoints (/ask, /health)
│   ├── ai.py               # Claude API calls (classify + generate)
│   ├── prompts.py          # System prompts V1 and V2
│   ├── models.py           # Pydantic request/response models
│   ├── config.py           # API key and model configuration
│   ├── database.py         # SQLite database setup and queries
│   ├── mock_data.py        # Seed data (lecturers, exams, FAQs)
│   ├── requirements.txt    # Python dependencies
│   └── tests/
│       ├── test_ai.py      # Unit tests for AI functions
│       ├── test_prompts.py # Unit tests for prompts
│       └── test_routes.py  # Integration tests for endpoints
├── docs/
│   ├── SRS.docx            # System requirements specification
│   └── test_report.md      # AI experiment report
├── Dockerfile              # Multi-stage Docker image (backend)
├── docker-compose.yml      # Runs backend + frontend together
└── README.md
```

**Request Flow | זרימת בקשה:**
```
Student Question
      ↓
  routes.py  →  classify_intent()  →  Claude (fast call)
      ↓
  generate_answer()  →  Claude (streaming)
      ↓
  Structured Response (JSON)
```

---

## ⚙️ Installation | התקנה

### Prerequisites | דרישות מקדימות
- Python 3.10+
- Anthropic API Key

### Steps | שלבים

**1. Clone the repository | שכפול הפרויקט**
```bash
git clone https://github.com/Sliman1012/smart-campus-assistant.git
cd smart-campus-assistant
```

**2. Install dependencies | התקנת תלויות**
```bash
cd backend
pip install -r requirements.txt
```

**3. Set up environment variables | הגדרת משתני סביבה**

Create a `.env` file inside the `backend/` folder:
```
ANTHROPIC_API_KEY=your_api_key_here
```

**4. Run the server | הרצת השרת**
```bash
py -m uvicorn main:app --reload
```

The server will be available at: `http://127.0.0.1:8000`

---

## 🔑 Environment Variables | משתני סביבה

| Variable | Description | Required |
|----------|-------------|----------|
| `ANTHROPIC_API_KEY` | Your Anthropic API key from console.anthropic.com | ✅ Yes |

---

## 🚀 API Endpoints | נקודות קצה

### POST /ask
Accepts a student question and returns an AI-generated answer.

**Request:**
```json
{
  "question": "When is the Algorithms exam?",
  "prompt_version": "v1"
}
```

**Response:**
```json
{
  "question": "When is the Algorithms exam?",
  "intent": "exam_info",
  "answer": "The Algorithms exam is on April 17, 2026 at 09:00 in Hall 3.",
  "is_fallback": false,
  "response_time_seconds": 1.23
}
```

### GET /health
Returns server status.
```json
{"status": "ok"}
```

---

## 🐳 Docker

Build and run the entire system with one command:

```bash
ANTHROPIC_API_KEY=sk-ant-... docker-compose up --build
```

- Backend: http://localhost:8000
- Frontend: http://localhost:8080

The Dockerfile uses a **multi-stage build** to keep the image small.

---

## 🧪 Running Tests | הרצת בדיקות

```bash
cd backend
py -m pytest tests/ -v
```

Expected output | פלט צפוי:
```
31 passed in 2.25s ✅
```

---

## 🗄️ Database | מסד נתונים

The system uses a local **SQLite** database (`campus.db`) that is created automatically on first run and seeded with data from `mock_data.py`.

המערכת משתמשת במסד נתונים **SQLite** מקומי שנוצר אוטומטית בהרצה הראשונה.

**Tables | טבלאות:**
- `lecturers` — 5 lecturers with office hours and contact info
- `exams` — 10 exams (final and midterm)
- `faqs` — 13 FAQ entries covering common campus questions

---

## 🛡️ Fallback Mechanism | מנגנון גיבוי

When Claude cannot answer from the campus data, it responds with `FALLBACK:`.
`ai.py` detects this prefix and returns a safe standard message instead of an incorrect answer, with `is_fallback: true` in the response.

> *"I'm not sure I have the right information for that. I can help you with lecturer info, exam schedules, office locations, course staff, technical issues, and general campus questions."*

---

## 🤖 AI Prompts | פרומפטים

The system supports two prompt versions:

| Version | Description |
|---------|-------------|
| V1 | Full structured prompt with all campus data |
| V2 | Minimal prompt for comparison and testing |

---

## 👨‍💻 Author | מחבר

Built by **Sliman** as part of the Smart Campus Assistant project.
Model used: `claude-haiku-4-5` via Anthropic API.