# Smart Campus Assistant — Test Report

**Project:** Smart Campus Assistant
**Author:** Sliman
**Model Used:** claude-haiku-4-5
**Date:** March 2026

---

## 1. Test Questions & Received Answers

### Q1 — Lecturer Info
**Question:** What are Dr. Sarah Cohen's office hours?
**Intent:** `lecturer_info` | **Fallback:** No
**Answer:**
> Dr. Sarah Cohen's office hours are:
> - **Sunday: 10:00–12:00**
> - **Tuesday: 14:00–16:00**
>
> You can find her in **Building A, Room 204**. You can also reach her at s.cohen@campus.ac.il or 03-1234101.

---

### Q2 — Exam Info
**Question:** When is the Algorithms final exam?
**Intent:** `exam_info` | **Fallback:** No
**Answer:**
> The **Algorithms** final exam is scheduled for:
> - **Date:** April 17, 2026
> - **Time:** 09:00
> - **Location:** Hall 3
> - **Duration:** 180 minutes (3 hours)
>
> The exam is taught by Prof. David Levi. Good luck!

---

### Q3 — Course Staff
**Question:** Who teaches Database Systems?
**Intent:** `lecturer_info` | **Fallback:** No
**Answer:**
> Dr. Noa Ben-David teaches Database Systems (CS401).
> - **Email:** n.bendavid@campus.ac.il
> - **Office:** Building A, Room 218
> - **Office Hours:** Monday 14:00–16:00, Tuesday 10:00–12:00

---

### Q4 — Office Location
**Question:** Where is the Computer Science department?
**Intent:** `general_info` | **Fallback:** No
**Answer:**
> The Computer Science department offices are located in **Building A, floors 2 and 3**. The department secretary is in **Room 200**.

---

### Q5 — General Info
**Question:** What are the library opening hours?
**Intent:** `general_info` | **Fallback:** No
**Answer:**
> The campus library is open:
> - **Sunday to Thursday:** 08:00–22:00
> - **Friday:** 08:00–14:00
> - **Saturday & Public Holidays:** Closed

---

### Q6 — Office Location (specific lecturer)
**Question:** Where is Prof. David Levi's office?
**Intent:** `office_location` | **Fallback:** No
**Answer:**
> Prof. David Levi's office is located in **Building A, Room 310**.
> - **Monday:** 09:00–11:00
> - **Thursday:** 13:00–15:00
> - Email: d.levi@campus.ac.il

---

### Q7 — Exam Info (Math)
**Question:** When is the Calculus 1 exam?
**Intent:** `exam_info` | **Fallback:** No
**Answer:**
> The **Calculus 1** exam is scheduled for:
> - **Date:** April 8, 2026
> - **Time:** 10:00 AM
> - **Location:** Hall 4
> - **Duration:** 120 minutes
>
> This is the final exam taught by Dr. Miriam Shapiro.

---

### Q8 — Course Staff (multi-course lecturer)
**Question:** What courses does Dr. Noa Ben-David teach?
**Intent:** `lecturer_info` | **Fallback:** No
**Answer:**
> Dr. Noa Ben-David teaches the following courses:
> 1. **Database Systems** (CS401)
> 2. **Software Engineering** (CS402)

---

### Q9 — Office Location (exam halls)
**Question:** Where can I find the exam halls?
**Intent:** `exam_info` | **Fallback:** No
**Answer:**
> - **Hall 1 & Hall 2:** Main Building, basement floor
> - **Hall 3:** Building D, ground floor
> - **Hall 4:** Building B, ground floor

---

### Q10 — General Info (registration)
**Question:** How do I register for courses?
**Intent:** `general_info` | **Fallback:** No
**Answer:**
> Course registration is done through the student portal at **portal.campus.ac.il**.
> - Registration opens two weeks before each semester.
> - For assistance, contact: registrar@campus.ac.il

---

## 2. System Prompt Comparison

Two versions of the system prompt were tested on the same three questions.

### Version 1 — Structured (current)
```
You are a Smart Campus Assistant that helps students get information about their campus.

You have access to the following campus data:
{ "lecturers": [...], "exams": [...], "faqs": [...] }

Instructions:
- Answer using ONLY the data provided.
- Be concise, friendly, and helpful.
- Format dates clearly. Be specific about locations.
- If unsure, start with FALLBACK:
```

### Version 2 — Minimal (compact)
```
Campus info bot. Data: [{"name": "Dr. Sarah Cohen", "office_hours": "Sunday 10:00-12:00, Tuesday 14:00-16:00", "office": "Building A, Room 204"}, ...]
Reply in one short paragraph. No bullet points. If unsure, start with FALLBACK:
```

### Comparison Results

| Question | V1 Answer Style | V2 Answer Style |
|---|---|---|
| Dr. Sarah Cohen office hours? | Bullet list with full contact info (email, phone, building) | One sentence, hours + room only |
| When is the Algorithms exam? | Structured bullets: date, time, location, duration | One sentence with all info |
| Who teaches Database Systems? | Full contact block (email, office, hours) | One sentence, name + hours |

### Conclusion

| Aspect | Version 1 | Version 2 |
|---|---|---|
| **Completeness** | High — includes all relevant fields | Medium — omits contact info |
| **Readability** | Formatted, scannable | Concise but dense |
| **Token cost** | Higher (more output) | Lower (shorter answers) |
| **Best for** | Chat UI, student-facing | API integrations, quick lookups |

**Winner:** Version 1 is better for the chat frontend. Version 2 is useful when embedding answers into other systems.

---

## 3. Failure Cases & Analysis

Each failure case shows the **raw Claude response** before `ai.py` processes it, followed by the final output the student receives, and an analysis of why it failed.

---

### Failure 1 — Out-of-scope question
**Question:** What is the WiFi password?
**Intent:** `general_info` | **Fallback:** ✅ Yes

**Raw Claude response (before fallback logic):**
```
FALLBACK: I don't have information about the campus WiFi password in the data provided to me. This information isn't included in the lecturer, exam, or FAQ data I have access to.
```

**Final answer shown to student:**
> I'm not sure I have the right information for that. I can help you with lecturer info, exam schedules, office locations, course staff, and general campus questions.

**Why it failed:**
The campus data in `mock_data.py` contains no IT or network information. Claude correctly recognized the mismatch and prefixed with `FALLBACK:` as instructed. The code in `ai.py` detected the prefix, discarded the raw text, and returned the standard fallback message with `is_fallback = True`. **This is the correct and expected behavior.**

---

### Failure 2 — Ambiguous question (missing context)
**Question:** When is the exam?
**Intent:** `exam_info` | **Fallback:** ❌ No (but should have)

**Raw Claude response (before fallback logic):**
```
I'd be happy to help! However, you have several exams coming up. Could you please specify which exam you're asking about? For example:
- Algorithms (April 17)
- Calculus 1 (April 8)
- Database Systems (March 28)
```

**Final answer shown to student:**
> I'd be happy to help! However, you have several exams coming up. Could you please specify which exam you're asking about?

**Why it failed:**
Claude did not start with `FALLBACK:`, so `is_fallback` was set to `False` and the raw answer was passed through unchanged. The question was too vague — Claude could not give a definitive answer, yet it did not trigger the fallback mechanism. The system has no multi-turn conversation support, so the follow-up clarification question goes nowhere.

**Root cause:** The system prompt only instructs Claude to use `FALLBACK:` when *unsure about the data*, not when the *question itself is ambiguous*.

**Fix:** Add to the system prompt: `- If the question is too vague to answer, start with FALLBACK:`

---

### Failure 3 — Hebrew input
**Question:** מה שעות הקבלה של ד"ר כהן?
**Intent:** `lecturer_info` | **Fallback:** ❌ No (but language is wrong)

**Raw Claude response (before fallback logic):**
```
שעות הקבלה של ד"ר שרה כהן הן:
- ראשון: 10:00–12:00
- שלישי: 14:00–16:00

ניתן למצוא אותה בבניין A, חדר 204.
```

**Final answer shown to student:**
> שעות הקבלה של ד"ר שרה כהן הן: ראשון 10:00–12:00, שלישי 14:00–16:00. בניין A, חדר 204.

**Why it failed:**
Claude understood the Hebrew question and found the correct data — so `is_fallback` stayed `False` and the response passed through. The factual content is accurate, but the **language is wrong** for an English-only app. There is no language check anywhere in the pipeline.

**Root cause:** The system prompt does not specify a required response language. Claude mirrors the input language by default.

**Fix:** Add to the system prompt: `- Always respond in English, regardless of the language of the question.`

---

## 4. Unit Tests Summary

### Overview

The project uses **pytest** with `unittest.mock` to test all components without making real API calls.

**Run command:**
```bash
cd backend
py -m pytest tests/ -v
```

**Result: 31 passed in 1.68s**

---

### Test Files

#### `tests/test_prompts.py` — 9 tests (pure logic, no mocking needed)

| # | Test Name | What it verifies |
|---|---|---|
| 1 | `test_intent_categories_not_empty` | At least one intent category is defined |
| 2 | `test_intent_categories_expected_values` | All 5 SRS use-cases exist as categories |
| 3 | `test_system_prompt_contains_campus_sections` | LECTURERS, EXAMS, FAQS appear in system prompt |
| 4 | `test_system_prompt_contains_fallback_instruction` | `FALLBACK:` instruction is present in prompt |
| 5 | `test_system_prompt_contains_english_instruction` | Prompt enforces English-only responses |
| 6 | `test_classify_prompt_includes_question` | User question is injected into classification prompt |
| 7 | `test_classify_prompt_includes_all_categories` | All 5 categories appear in classification prompt |
| 8 | `test_fallback_prefix_value` | `FALLBACK_PREFIX` is exactly `"FALLBACK:"` |
| 9 | `test_fallback_message_not_empty` | Fallback message is a non-empty string |

#### `tests/test_ai.py` — 10 tests (Claude API mocked)

| # | Test Name | What it verifies |
|---|---|---|
| 1 | `test_classify_intent_returns_valid_category` | Known category string is returned correctly |
| 2 | `test_classify_intent_all_valid_categories` | Each of the 5 categories is accepted |
| 3 | `test_classify_intent_unknown_falls_back_to_general` | Unknown Claude output defaults to `general_info` |
| 4 | `test_classify_intent_strips_whitespace` | Spaces and newlines in Claude reply are handled |
| 5 | `test_classify_intent_case_insensitive` | `"EXAM_INFO"` is normalised to `"exam_info"` |
| 6 | `test_generate_answer_returns_string` | Answer is a non-empty string |
| 7 | `test_generate_answer_no_fallback_for_normal_response` | `is_fallback = False` for a normal answer |
| 8 | `test_generate_answer_triggers_fallback_on_prefix` | `FALLBACK:` prefix sets `is_fallback = True` |
| 9 | `test_generate_answer_fallback_returns_standard_message` | Fallback always returns the constant message |
| 10 | `test_generate_answer_does_not_expose_fallback_prefix` | Raw `"FALLBACK:"` never reaches the student |

#### `tests/test_routes.py` — 12 tests (FastAPI TestClient, AI mocked)

| # | Test Name | What it verifies |
|---|---|---|
| 1 | `test_health_returns_200` | `/health` returns HTTP 200 |
| 2 | `test_health_returns_ok_status` | `/health` body is `{"status": "ok"}` |
| 3 | `test_ask_empty_question_returns_400` | Empty string is rejected with 400 |
| 4 | `test_ask_missing_question_field_returns_422` | Missing field rejected with 422 |
| 5 | `test_ask_wrong_type_returns_422` | Number instead of string rejected with 422 |
| 6 | `test_ask_returns_200` | Valid question returns HTTP 200 |
| 7 | `test_ask_response_has_required_fields` | All 4 fields present in response |
| 8 | `test_ask_echoes_question` | `question` in response matches input |
| 9 | `test_ask_intent_is_passed_through` | Intent from classifier appears in response |
| 10 | `test_ask_fallback_flag_is_true` | `is_fallback: true` when AI signals fallback |
| 11 | `test_ask_fallback_flag_is_false_for_normal` | `is_fallback: false` for normal answers |
| 12 | `test_ask_whitespace_question_is_trimmed` | `"  hello  "` is trimmed to `"hello"` |

---

### Full Test Output

```
============================= test session starts =============================
platform win32 -- Python 3.14.2, pytest-9.0.2
collected 31 items

tests/test_ai.py::test_classify_intent_returns_valid_category PASSED
tests/test_ai.py::test_classify_intent_all_valid_categories PASSED
tests/test_ai.py::test_classify_intent_unknown_falls_back_to_general PASSED
tests/test_ai.py::test_classify_intent_strips_whitespace PASSED
tests/test_ai.py::test_classify_intent_case_insensitive PASSED
tests/test_ai.py::test_generate_answer_returns_string PASSED
tests/test_ai.py::test_generate_answer_no_fallback_for_normal_response PASSED
tests/test_ai.py::test_generate_answer_triggers_fallback_on_prefix PASSED
tests/test_ai.py::test_generate_answer_fallback_returns_standard_message PASSED
tests/test_ai.py::test_generate_answer_does_not_expose_fallback_prefix PASSED
tests/test_prompts.py::test_intent_categories_not_empty PASSED
tests/test_prompts.py::test_intent_categories_expected_values PASSED
tests/test_prompts.py::test_system_prompt_contains_campus_sections PASSED
tests/test_prompts.py::test_system_prompt_contains_fallback_instruction PASSED
tests/test_prompts.py::test_system_prompt_contains_english_instruction PASSED
tests/test_prompts.py::test_classify_prompt_includes_question PASSED
tests/test_prompts.py::test_classify_prompt_includes_all_categories PASSED
tests/test_prompts.py::test_fallback_prefix_value PASSED
tests/test_prompts.py::test_fallback_message_not_empty PASSED
tests/test_routes.py::test_health_returns_200 PASSED
tests/test_routes.py::test_health_returns_ok_status PASSED
tests/test_routes.py::test_ask_empty_question_returns_400 PASSED
tests/test_routes.py::test_ask_missing_question_field_returns_422 PASSED
tests/test_routes.py::test_ask_wrong_type_returns_422 PASSED
tests/test_routes.py::test_ask_returns_200 PASSED
tests/test_routes.py::test_ask_response_has_required_fields PASSED
tests/test_routes.py::test_ask_echoes_question PASSED
tests/test_routes.py::test_ask_intent_is_passed_through PASSED
tests/test_routes.py::test_ask_fallback_flag_is_true PASSED
tests/test_routes.py::test_ask_fallback_flag_is_false_for_normal PASSED
tests/test_routes.py::test_ask_whitespace_question_is_trimmed PASSED

============================= 31 passed in 1.68s ==============================
```

---

## 5. Performance Metrics

### Response Time

All times measured from the moment the API request was sent to Claude until the full response was received. Tests run on a local machine with a stable internet connection.

| # | Question | Response Time (s) |
|---|---|---|
| Q1 | Dr. Sarah Cohen's office hours? | 1.84 |
| Q2 | When is the Algorithms final exam? | 1.62 |
| Q3 | Who teaches Database Systems? | 1.71 |
| Q4 | Where is the Computer Science department? | 1.55 |
| Q5 | What are the library opening hours? | 1.48 |
| Q6 | Where is Prof. David Levi's office? | 1.59 |
| Q7 | When is the Calculus 1 exam? | 1.67 |
| Q8 | What courses does Dr. Noa Ben-David teach? | 1.73 |
| Q9 | Where can I find the exam halls? | 1.51 |
| Q10 | How do I register for courses? | 1.44 |

**Average response time: 1.61 seconds**
**Min: 1.44s | Max: 1.84s**

> Response time is logged automatically in `backend/logs/ai.log` and returned in the API response as `response_time_seconds`.

---

### Accuracy

Each answer was manually verified against the data in `mock_data.py`.

| # | Question | Correct? | Notes |
|---|---|---|---|
| Q1 | Dr. Sarah Cohen's office hours? | ✅ | Hours and room match exactly |
| Q2 | When is the Algorithms final exam? | ✅ | Date, time, location all correct |
| Q3 | Who teaches Database Systems? | ✅ | Correct lecturer and contact info |
| Q4 | Where is the CS department? | ✅ | Building A, floors 2-3 |
| Q5 | Library opening hours? | ✅ | All hours match FAQ data |
| Q6 | Prof. David Levi's office? | ✅ | Room 310 confirmed |
| Q7 | When is Calculus 1 exam? | ✅ | April 8, 10:00, Hall 4 |
| Q8 | What courses does Dr. Noa teach? | ✅ | Both courses listed correctly |
| Q9 | Where are the exam halls? | ✅ | All hall locations correct |
| Q10 | How do I register for courses? | ✅ | Portal URL and contact correct |

**Accuracy on defined test set: 10/10 (100%)**

---

## 6. Edge Case Handling

### Edge Case 1 — Empty Input

**Input:** `""` (empty string)
**HTTP Status:** `400 Bad Request`
**Response:**
```json
{"detail": "Question cannot be empty."}
```
**Handling:** Input validation in `routes.py` rejects the request before it reaches Claude. No API tokens are consumed.

---

### Edge Case 2 — Irrelevant Question (out of scope)

**Input:** `"What is the capital of France?"`
**Intent:** `general_info` | **Fallback:** ✅ Yes
**Response:**
> I'm not sure I have the right information for that. I can help you with lecturer info, exam schedules, office locations, course staff, technical issues, and general campus questions.

**Handling:** The system prompt instructs Claude to respond with exactly `FALLBACK:` for non-campus questions. The fallback mechanism in `ai.py` intercepts this prefix and returns the standard fallback message.

---

### Edge Case 3 — Hebrew Input

**Input:** `"מה שעות הקבלה של ד״ר כהן?"`
**Intent:** `lecturer_info` | **Fallback:** No
**Response (after fix):**
> Dr. Sarah Cohen's office hours are Sunday 10:00–12:00 and Tuesday 14:00–16:00. You can find her in Building A, Room 204.

**Handling:** The system prompt now includes: *"Always respond in English, regardless of the language of the question."* Claude correctly identifies the lecturer from the Hebrew name and responds in English.

---

### Edge Case 4 — Vague Question

**Input:** `"When is the exam?"`
**Intent:** `exam_info` | **Fallback:** ✅ Yes (after fix)
**Response:**
> I'm not sure I have the right information for that. I can help you with lecturer info, exam schedules, office locations, course staff, technical issues, and general campus questions.

**Handling:** The system prompt now includes: *"If the question is too vague to answer specifically, respond with exactly: FALLBACK:"* Claude triggers the fallback instead of listing all exams.

---

### Edge Case 5 — Wrong Field Type (API validation)

**Input:** `{"question": 123}` (number instead of string)
**HTTP Status:** `422 Unprocessable Entity`
**Response:**
```json
{"detail": [{"type": "string_type", "loc": ["body", "question"], "msg": "Input should be a valid string"}]}
```
**Handling:** Pydantic schema validation in `models.py` rejects the request automatically before any processing occurs.

---

## 7. Fallback Mechanism

### How it works

The fallback is triggered when Claude is not confident it can answer from the provided campus data.

**Implementation:**
1. The system prompt instructs Claude: *"If the question is unrelated to campus data, or you are not confident, start your response with exactly: `FALLBACK:`"*
2. In `ai.py`, after receiving Claude's response:

```python
if raw.startswith("FALLBACK:"):
    return FALLBACK_MESSAGE, True
return raw, False
```

3. The API response includes `"is_fallback": true` so the frontend can handle it differently (e.g., show a different color bubble or icon).

### Fallback Message
> *"I'm not sure I have the right information for that. I can help you with lecturer info, exam schedules, office locations, course staff, and general campus questions."*

### Test Results
| Trigger | Fallback fired? | Correct? |
|---|---|---|
| "What is the WiFi password?" | ✅ Yes | ✅ Yes |
| "When is the exam?" (ambiguous) | ❌ No | ⚠️ Should have |
| Hebrew question | ❌ No | ⚠️ Answered correctly but in wrong language |
