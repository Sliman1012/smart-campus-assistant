"""
ai.py
-----
All Claude API calls are isolated here.
- classify_intent(): one fast call to label the user's question.
- generate_answer(): streaming call that returns the campus answer.

To swap Claude for another model or provider, only this file needs to change.
"""

import os
import time
from datetime import datetime
from config import client, MODEL
from prompts import PROMPTS, INTENT_CATEGORIES, classify_prompt, FALLBACK_PREFIX, FALLBACK_MESSAGE

# ---------------------------------------------------------------------------
# Logging — writes directly to backend/logs/ai.log using plain file I/O
# ---------------------------------------------------------------------------
_LOG_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "logs", "ai.log")
os.makedirs(os.path.dirname(_LOG_PATH), exist_ok=True)


def _log(label: str, message: str) -> None:
    ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    line = f"{ts}  {label}  {message}"
    print(line, flush=True)
    with open(_LOG_PATH, "a", encoding="utf-8") as f:
        f.write(line + "\n")


def classify_intent(question: str) -> str:
    """
    Send a short classification request to Claude.

    Returns one of the INTENT_CATEGORIES strings.
    Falls back to 'general_info' if the model returns an unexpected value.
    """
    response = client.messages.create(
        model=MODEL,
        max_tokens=50,
        messages=[{"role": "user", "content": classify_prompt(question)}],
    )
    raw = response.content[0].text.strip().lower().replace(" ", "_")
    intent = raw if raw in INTENT_CATEGORIES else "general_info"
    _log("INTENT", f"question={question!r}  raw={raw!r}  intent={intent}")
    return intent


def generate_answer(question: str, prompt_version: str = "v1") -> tuple[str, bool]:
    """
    Send the user's question to Claude with the full campus dataset as context.

    Args:
        question: The student's question.
        prompt_version: "v1" (structured) or "v2" (minimal). Defaults to "v1".

    Returns:
        answer (str): The response text to show the student.
        is_fallback (bool): True when Claude could not confidently answer
                            from the provided data.
    """
    system = PROMPTS.get(prompt_version, PROMPTS["v1"])
    messages = [{"role": "user", "content": question}]

    if prompt_version == "v2":
        messages = [{"role": "user", "content": f"ONLY use your system prompt data. Question: {question}. If not in data: FALLBACK:"}]

    _log("REQUEST", "=" * 50)
    _log("REQUEST", f"version={prompt_version}  question={question!r}")
    _log("SYSTEM ", f"first 300 chars: {system[:300]!r}")
    _log("USER   ", f"message={messages[0]['content']!r}")

    t_start = time.time()
    with client.messages.stream(
        model=MODEL,
        max_tokens=512,
        system=system,
        messages=messages,
    ) as stream:
        raw = stream.get_final_message().content[0].text.strip()
    elapsed = round(time.time() - t_start, 2)

    _log("RESPONSE", f"raw={raw!r}")
    _log("TIMING  ", f"response_time={elapsed}s")

    if raw.startswith(FALLBACK_PREFIX):
        _log("RESULT", "fallback=True")
        return FALLBACK_MESSAGE, True, elapsed

    _log("RESULT", "fallback=False")
    return raw, False, elapsed
