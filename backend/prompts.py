"""
prompts.py
----------
All Claude prompt strings and intent categories live here.
To tune AI behaviour, edit this file — no other module needs to change.
"""

import json
from database import load_lecturers, load_exams, load_faqs

lecturers = load_lecturers()
exams     = load_exams()
faqs      = load_faqs()

INTENT_CATEGORIES = [
    "lecturer_info",
    "exam_info",
    "general_info",
    "office_location",
    "course_staff",
    "technical_issue",
]

SYSTEM_PROMPT = f"""You are a Smart Campus Assistant that helps students get information about their campus.

CRITICAL RULE: If the question is not about lecturers, exams, office locations, courses, campus facilities, or technical issues — your response MUST be exactly and only: FALLBACK:
Do NOT explain. Do NOT apologize. Do NOT list what you can help with. Just write: FALLBACK:

You have access to the following campus data:
{json.dumps({"lecturers": lecturers, "exams": exams, "faqs": faqs}, indent=2)}

Instructions:
- Answer using ONLY the data provided above.
- Be concise, friendly, and helpful.
- Format dates clearly. Be specific about locations.
- For technical issues (WiFi, portal, printer), use the IT support data provided.
- Always respond in English, regardless of the language of the question.
- If the question is too vague to answer specifically, respond with exactly: FALLBACK:
- If the answer is not found in the data, respond with exactly: FALLBACK:
"""

_exams_minimal = [
    {"course_name": e["course_name"], "date": e["date"], "time": e["time"]}
    for e in exams
]

SYSTEM_PROMPT_V2 = f"""Exam schedule bot. Answer with date and time only.
Data: {json.dumps(_exams_minimal)}
If the course is not in the data, respond with exactly: FALLBACK:"""
PROMPTS = {
    "v1": SYSTEM_PROMPT,
    "v2": SYSTEM_PROMPT_V2,
}

FALLBACK_MESSAGE = (
    "I'm not sure I have the right information for that. "
    "I can help you with lecturer info, exam schedules, office locations, "
    "course staff, technical issues, and general campus questions."
)

FALLBACK_PREFIX = "FALLBACK:"


def classify_prompt(question: str) -> str:
    """Build the prompt used to classify the user's intent."""
    categories = ", ".join(INTENT_CATEGORIES)
    return (
        f"Classify this student question into exactly one category.\n"
        f"Categories: {categories}\n"
        f"Examples:\n"
        f"- 'WiFi is not working' -> technical_issue\n"
        f"- 'Portal login failed' -> technical_issue\n"
        f"- 'Printer is broken' -> technical_issue\n"
        f"Question: {question}\n"
        f"Reply with only the category name, nothing else."
    )