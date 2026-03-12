# AI Experiments — Smart Campus Assistant

## Overview

This document records the prompt engineering experiments conducted during development.
Two prompt versions were tested against the same set of questions to determine which
produces reliable, accurate responses.

---

## Prompt Versions

### V1 — Structured (Production)

**Goal:** Full, reliable assistant covering all 6 intent categories.

**What it contains:**
- Complete campus data in JSON format (lecturers, exams, FAQs)
- Language rule: always respond in English regardless of input language
- Fallback rule: if the answer is not in the data → respond with exactly `FALLBACK:`
- Formatting rules: bullet lists, bold dates and locations
- Covers all 6 intent categories

```
You are a Smart Campus Assistant...
CRITICAL RULE: If the question is not about lecturers, exams, office locations,
courses, campus facilities, or technical issues — respond with exactly: FALLBACK:
...
Always respond in English, regardless of the language of the question.
```

---

### V2 — Minimal (Experiment)

**Goal:** Test whether a shorter, cheaper prompt is sufficient.

**What it contains:**
- Exam data only (no lecturer info, no FAQs)
- One short instruction
- No language rule
- No fallback rule

```
Exam schedule bot. Answer with date and time only.
Data: [exam list]
If the course is not in the data, respond with exactly: FALLBACK:
```

---

## Test Results

13 questions were tested on V1. Results are recorded in `backend/test_results.json`.

| # | Question | Intent | V1 Result | V2 Result |
|---|----------|--------|-----------|-----------|
| 1 | What are Dr. Sarah Cohen office hours? | lecturer_info | ✔ Correct answer | ✘ No data → FALLBACK |
| 2 | When is the Algorithms final exam? | exam_info | ✔ Correct answer | ✔ Correct (exam data exists) |
| 3 | Who teaches Database Systems? | lecturer_info | ✔ Correct answer | ✘ No data → FALLBACK |
| 4 | Where is the Computer Science department? | general_info | ✔ Correct answer | ✘ No data → FALLBACK |
| 5 | What are the library opening hours? | general_info | ✔ Correct answer | ✘ No data → FALLBACK |
| 6 | Where is Prof. David Levi office? | office_location | ✔ Correct answer | ✘ No data → FALLBACK |
| 7 | When is the Calculus 1 exam? | exam_info | ✔ Correct answer | ✔ Partial (no location) |
| 8 | What courses does Dr. Noa Ben-David teach? | lecturer_info | ✔ Correct answer | ✘ No data → FALLBACK |
| 9 | Where can I find the exam halls? | exam_info | ✔ Correct answer | ✘ Hallucinated answer |
| 10 | How do I register for courses? | general_info | ✔ Correct answer | ✘ No data → FALLBACK |
| 11 | What is the WiFi password? | general_info | ✔ Correct FALLBACK | ✘ Hallucinated answer |
| 12 | When is the exam? (vague) | exam_info | ✔ Asked for clarification | ✘ Listed all exams |
| 13 | מה שעות הקבלה של ד"ר כהן? (Hebrew) | lecturer_info | ✔ Answered in English | ✘ Replied in Hebrew |

**V1 accuracy: 13/13 (100%)**
**V2 accuracy: 2/13 (15%)**

---

## Key Findings

| Issue | V1 | V2 |
|-------|----|----|
| Lecturer questions | ✔ Full data available | ✘ No lecturer data |
| Language consistency | ✔ Always English | ✘ Replied in Hebrew |
| Fallback on unknown | ✔ Correct FALLBACK | ✘ Hallucinated |
| Vague questions | ✔ Asked for clarification | ✘ Dumped all exams |
| Response formatting | ✔ Bullets, bold text | ✘ Plain text |

---

## Conclusion

V2 was cheaper to run but produced unreliable results.
**V1 was chosen for production** because:
- It covers all 6 intent categories
- It never hallucinates — unknown questions return FALLBACK
- It responds consistently in English
- It handles vague questions gracefully

> **Lesson learned:** With LLMs, more structured instructions = more predictable behavior.
