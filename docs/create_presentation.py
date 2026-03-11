"""
Smart Campus Assistant — Clean Cyber Presentation
Run: cd docs && py create_presentation.py
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
import os

BG    = RGBColor(0x05, 0x09, 0x12)
PANEL = RGBColor(0x0C, 0x18, 0x2B)
CYAN  = RGBColor(0x00, 0xE5, 0xFF)
BLUE  = RGBColor(0x29, 0x8F, 0xFF)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
GRAY  = RGBColor(0x6A, 0x9A, 0xBF)
DIM   = RGBColor(0x15, 0x28, 0x42)

W = Inches(13.33)
H = Inches(7.5)


def prs():
    p = Presentation()
    p.slide_width  = W
    p.slide_height = H
    return p

def slide(p):
    s = p.slides.add_slide(p.slide_layouts[6])
    f = s.background.fill; f.solid(); f.fore_color.rgb = BG
    return s

def r(s, x, y, w, h, c):
    sh = s.shapes.add_shape(1, x, y, w, h)
    sh.fill.solid(); sh.fill.fore_color.rgb = c
    sh.line.fill.background()
    return sh

def t(s, text, x, y, w, h, sz=18, bold=False, c=WHITE, align=PP_ALIGN.LEFT):
    tb = s.shapes.add_textbox(x, y, w, h)
    tf = tb.text_frame; tf.word_wrap = True
    p  = tf.paragraphs[0]; p.alignment = align
    ru = p.add_run(); ru.text = text
    ru.font.size = Pt(sz); ru.font.bold = bold; ru.font.color.rgb = c
    return tb

def bullets(s, lines, x, y, w, h, sz=17, c=WHITE):
    tb = s.shapes.add_textbox(x, y, w, h)
    tf = tb.text_frame; tf.word_wrap = True
    first = True
    for line in lines:
        p = tf.paragraphs[0] if first else tf.add_paragraph()
        first = False
        p.alignment = PP_ALIGN.LEFT
        ru = p.add_run(); ru.text = line
        ru.font.size = Pt(sz); ru.font.color.rgb = c

def card(s, x, y, w, h, title, lines, accent=CYAN, sz=16):
    r(s, x, y, w, h, PANEL)
    r(s, x, y, Pt(5), h, accent)          # left bar
    t(s, title, x+Inches(0.2), y+Inches(0.12), w-Inches(0.28), Inches(0.4),
      sz=15, bold=True, c=accent)
    r(s, x+Inches(0.2), y+Inches(0.56), w-Inches(0.38), Pt(1), DIM)
    bullets(s, lines, x+Inches(0.2), y+Inches(0.65), w-Inches(0.3), h-Inches(0.75),
            sz=sz, c=WHITE)

def hdr(s, title, sub=None):
    t(s, title, Inches(0.5), Inches(0.18), Inches(12.3), Inches(0.85),
      sz=34, bold=True, c=CYAN)
    r(s, Inches(0.5), Inches(1.06), Inches(12.3), Pt(1.5), CYAN)
    if sub:
        t(s, sub, Inches(0.5), Inches(1.12), Inches(12.3), Inches(0.35),
          sz=13, c=GRAY)


# ─── SLIDES ──────────────────────────────────────────────────────────────────

def s01(p):                          # Title
    s = slide(p)
    r(s, Inches(0), Inches(0), W, Inches(0.08), CYAN)
    r(s, Inches(0), Inches(7.42), W, Inches(0.08), CYAN)
    r(s, Inches(0), Inches(0), Inches(0.08), H, CYAN)

    t(s, "Smart Campus", Inches(0.55), Inches(1.2), W, Inches(1.3),
      sz=60, bold=True, c=WHITE)
    t(s, "Assistant", Inches(0.55), Inches(2.5), W, Inches(1.1),
      sz=60, bold=True, c=CYAN)
    t(s, "AI-Powered Campus Chatbot  ·  FastAPI + Claude AI",
      Inches(0.55), Inches(3.75), W, Inches(0.5), sz=18, c=GRAY)

    r(s, Inches(0.55), Inches(4.35), Inches(12.2), Pt(1), DIM)

    tags = ["FastAPI", "Claude AI", "SQLite", "Docker", "GitHub"]
    for i, tag in enumerate(tags):
        bx = Inches(0.55 + i*2.45)
        r(s, bx, Inches(4.6), Inches(2.2), Inches(0.5), PANEL)
        r(s, bx, Inches(4.6), Pt(4), Inches(0.5), CYAN)
        t(s, tag, bx+Inches(0.18), Inches(4.63), Inches(2.0), Inches(0.42),
          sz=14, bold=True, c=CYAN)

    t(s, "Sliman  ·  March 2026",
      Inches(0.55), Inches(5.45), W, Inches(0.4), sz=14, c=GRAY)


def s02(p):                          # Overview
    s = slide(p)
    hdr(s, "Project Overview", "4 Stages · 100 Points")

    stages = [
        ("A", "System\nAnalysis",    "20"),
        ("B", "Project\nManagement", "15"),
        ("C", "AI Service",          "55"),
        ("D", "Infrastructure",      "10"),
    ]
    for i, (tag, name, pts) in enumerate(stages):
        x = Inches(0.5 + i*3.2)
        r(s, x, Inches(1.6), Inches(3.0), Inches(2.4), PANEL)
        r(s, x, Inches(1.6), Pt(5), Inches(2.4), CYAN)
        t(s, f"Stage {tag}", x+Inches(0.22), Inches(1.68),
          Inches(2.7), Inches(0.35), sz=11, c=GRAY)
        t(s, name, x+Inches(0.22), Inches(2.05),
          Inches(2.7), Inches(0.75), sz=18, bold=True, c=WHITE)
        t(s, pts+" pts", x+Inches(0.22), Inches(2.82),
          Inches(2.7), Inches(0.6), sz=26, bold=True, c=CYAN)

    t(s, "How it works:", Inches(0.5), Inches(4.25), Inches(4), Inches(0.35),
      sz=13, bold=True, c=GRAY)

    flow = ["Frontend", "FastAPI", "Claude AI", "SQLite"]
    for i, item in enumerate(flow):
        x = Inches(0.5 + i*3.0)
        r(s, x, Inches(4.7), Inches(2.3), Inches(0.75), PANEL)
        r(s, x, Inches(4.7), Pt(4), Inches(0.75), BLUE)
        t(s, item, x+Inches(0.18), Inches(4.74),
          Inches(2.1), Inches(0.65), sz=14, bold=True, c=WHITE)
        if i < 3:
            t(s, "›", Inches(0.5+i*3.0+2.35), Inches(4.78),
              Inches(0.5), Inches(0.5), sz=20, bold=True, c=CYAN,
              align=PP_ALIGN.CENTER)


def s03(p):                          # Why these choices
    s = slide(p)
    hdr(s, "Why These Choices?", "The reasoning behind each technology decision")

    data = [
        ("FastAPI",       ["Fastest Python framework", "Auto-generates API docs", "→ Best for AI prototypes"]),
        ("Claude AI",     ["Fast, cheap, multilingual", "Great instruction-following", "→ Perfect for Q&A chatbots"]),
        ("SQLite",        ["Zero config, file-based", "No server needed", "→ Right size for this project"]),
        ("Docker",        ["Same env on any machine", "One command to run all", "→ Industry standard deploy"]),
    ]
    for i, (title, lines) in enumerate(data):
        x = Inches(0.5 + i*3.2)
        card(s, x, Inches(1.6), Inches(3.0), Inches(5.6), title, lines,
             accent=CYAN if i%2==0 else BLUE, sz=16)


def s04(p):                          # Stage A
    s = slide(p)
    hdr(s, "Stage A — System Analysis", "SRS Document · UML Diagrams · Edge Cases  ·  20 pts")

    card(s, Inches(0.5),  Inches(1.6), Inches(2.6), Inches(5.55),
         "SRS Document",
         ["System goals defined",
          "4 stakeholders identified",
          "Functional requirements",
          "Non-functional requirements",
          "Max response time: 2 sec"])

    card(s, Inches(10.2), Inches(1.6), Inches(2.6), Inches(5.55),
         "Edge Cases Handled",
         ["Empty input → 400",
          "Ambiguous → Fallback",
          "Hebrew input → English",
          "Wrong type → 422",
          "Out-of-scope → Fallback"],
         accent=BLUE)

    # Use Case Diagram image in the centre
    img_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "use_case.png")
    s.shapes.add_picture(img_path, Inches(3.3), Inches(1.6), Inches(6.6), Inches(5.55))


def s05(p):                          # Stage B
    s = slide(p)
    hdr(s, "Stage B — Project Management", "Backlog · Daily Log · Retrospective  ·  15 pts")

    card(s, Inches(0.5), Inches(1.6), Inches(4.0), Inches(5.55),
         "Product Backlog",
         ["User Stories for all stages",
          "Prioritized by value",
          "Complexity estimate per item",
          "Definition of Done per story"])

    card(s, Inches(4.7), Inches(1.6), Inches(4.0), Inches(5.55),
         "Daily Work Log",
         ["Day 1 — SRS & design",
          "Day 2 — FastAPI backend",
          "Day 3 — Claude AI + classify",
          "Day 4 — Fallback + tests",
          "Day 5 — Docker + GitHub"],
         accent=BLUE)

    card(s, Inches(8.9), Inches(1.6), Inches(3.9), Inches(5.55),
         "Retrospective",
         ["Worked: AI classification accurate",
          "Didn't: V2 prompt too minimal",
          "Response time < 2 sec  ✓",
          "Next: multi-language support"])


def s06(p):                          # AI Service
    s = slide(p)
    hdr(s, "Stage C — AI Service", "FastAPI + Claude AI · 6 Intent Categories · 55 pts")

    flow = [("POST /ask", CYAN), ("classify_intent()", BLUE),
            ("generate_answer()", CYAN), ("JSON Response", BLUE)]
    for i, (label, col) in enumerate(flow):
        x = Inches(0.5 + i*3.1)
        r(s, x, Inches(1.58), Inches(2.7), Inches(0.58), PANEL)
        r(s, x, Inches(1.58), Pt(4), Inches(0.58), col)
        t(s, label, x+Inches(0.18), Inches(1.62),
          Inches(2.5), Inches(0.5), sz=13, bold=True, c=col)
        if i < 3:
            t(s, "›", Inches(0.5+i*3.1+2.76), Inches(1.68),
              Inches(0.28), Inches(0.4), sz=18, bold=True, c=CYAN,
              align=PP_ALIGN.CENTER)

    card(s, Inches(0.5),  Inches(2.42), Inches(4.1), Inches(4.75),
         "6 Intent Categories",
         ["lecturer_info",
          "exam_info",
          "general_info",
          "office_location",
          "course_staff",
          "technical_issue"])

    card(s, Inches(4.75), Inches(2.42), Inches(4.1), Inches(4.75),
         "Campus Data",
         ["5 lecturers + office hours",
          "10 exams (final & midterm)",
          "13 FAQ entries",
          "SQLite — auto-seeded"],
         accent=BLUE)

    card(s, Inches(9.0),  Inches(2.42), Inches(3.8), Inches(4.75),
         "Response",
         ['intent: "exam_info"',
          'answer: "April 17, 09:00"',
          'is_fallback: false',
          'response_time: 1.62 s'])


def s07(p):                          # Prompt V1
    s = slide(p)
    hdr(s, "Prompt V1 — Structured", "Used in production · Complete · All 6 categories")

    card(s, Inches(0.5), Inches(1.6), Inches(5.8), Inches(5.55),
         "What V1 contains",
         ["All campus data in JSON format",
          "Formatting rules (bullet lists)",
          "Language rule: always English",
          "Fallback rule: ambiguous → FALLBACK:",
          "Covers all 6 intent categories",
          "→ 100% accuracy on test set"])

    card(s, Inches(6.6), Inches(1.6), Inches(6.2), Inches(5.55),
         "Sample output",
         ['Q: "When is the Algorithms exam?"',
          "",
          "Intent:  exam_info",
          "",
          "A: The Algorithms exam is on:",
          "   · April 17, 2026  at 09:00",
          "   · Exam Hall 3",
          "",
          "is_fallback: false  |  1.62 s"],
         accent=BLUE, sz=15)


def s08(p):                          # Prompt V2
    s = slide(p)
    hdr(s, "Prompt V2 — Minimal", "Experiment only · Fewer rules · What went wrong")

    card(s, Inches(0.5), Inches(1.6), Inches(5.8), Inches(5.55),
         "What V2 contains",
         ["Exam data only (no lecturer info)",
          "One short instruction",
          "No language rule",
          "No Fallback rule",
          "→ Cheaper but unreliable"])

    card(s, Inches(6.6), Inches(1.6), Inches(6.2), Inches(5.55),
         "What went wrong",
         ["Replied in Hebrew (no language rule)",
          "Listed all exams for vague questions",
          "Missed lecturer contact info",
          "",
          "Lesson learned:",
          "Less instructions = less control",
          "→ V1 is the right choice"],
         accent=BLUE, sz=15)


def s09(p):                          # Fallback
    s = slide(p)
    hdr(s, "Fallback Mechanism", "How the system handles unanswerable questions")

    r(s, Inches(0.5), Inches(1.55), Inches(12.3), Inches(0.65), PANEL)
    r(s, Inches(0.5), Inches(1.55), Pt(5), Inches(0.65), CYAN)
    t(s, 'Claude returns "FALLBACK:"  →  ai.py detects it  →  safe message  +  is_fallback = true',
      Inches(0.72), Inches(1.62), Inches(12.0), Inches(0.52), sz=15, c=WHITE)

    card(s, Inches(0.5),  Inches(2.4), Inches(4.1), Inches(3.3),
         "Out of Scope",
         ['Q: "What is the WiFi password?"',
          "No IT data in DB",
          "Claude returned FALLBACK:  ✓",
          "→ Mechanism worked"])

    card(s, Inches(4.8),  Inches(2.4), Inches(4.1), Inches(3.3),
         "Ambiguous Input",
         ['Q: "When is the exam?"',
          "No course name given",
          "Claude listed all exams",
          "→ Fix: add vague-Q rule"],
         accent=BLUE)

    card(s, Inches(9.1),  Inches(2.4), Inches(3.8), Inches(3.3),
         "Language (V2 only)",
         ["V2: no language rule",
          "Claude replied in Hebrew",
          "V1 fixed: 'Always English'",
          "→ Current system works  ✓"])

    t(s, '"I\'m not sure I have the right information. I can help with lecturer info, exams, offices, and technical issues."',
      Inches(0.5), Inches(5.9), Inches(12.3), Inches(0.5), sz=13, c=GRAY,
      align=PP_ALIGN.CENTER)


def s10(p):                          # Tests
    s = slide(p)
    hdr(s, "Unit Testing — 31 Tests", "pytest · unittest.mock · All passed · 1.68 s")

    for num, label, acc, i in [
        ("10",    "test_ai.py",      CYAN, 0),
        ("9",     "test_prompts.py", BLUE, 1),
        ("12",    "test_routes.py",  CYAN, 2),
        ("31",    "Total  ✓",        BLUE, 3),
        ("1.68s", "Runtime",         CYAN, 4),
    ]:
        x = Inches(0.5 + i*2.56)
        r(s, x, Inches(1.6), Inches(2.4), Inches(1.45), PANEL)
        r(s, x, Inches(1.6), Pt(5), Inches(1.45), acc)
        t(s, num, x, Inches(1.75), Inches(2.4), Inches(0.75),
          sz=36, bold=True, c=acc, align=PP_ALIGN.CENTER)
        t(s, label, x, Inches(2.52), Inches(2.4), Inches(0.38),
          sz=12, c=GRAY, align=PP_ALIGN.CENTER)

    card(s, Inches(0.5), Inches(3.28), Inches(5.8), Inches(3.9),
         "What is tested",
         ["classify_intent() returns valid category",
          "Unknown intent falls back correctly",
          "FALLBACK: prefix triggers is_fallback=true",
          "Empty question returns 400",
          "POST /ask returns correct JSON"])

    card(s, Inches(6.6), Inches(3.28), Inches(6.2), Inches(3.9),
         "How tests are isolated",
         ["Real Claude API is never called",
          "unittest.mock patches the client",
          "Tests run instantly — zero cost",
          "Each test is independent",
          "→ Safe to run anytime"],
         accent=BLUE)


def s11(p):                          # Results
    s = slide(p)
    hdr(s, "Results & Performance", "10 questions · 100 % accuracy · Avg 1.61 s")

    qa = [
        ("Dr. Cohen's office hours",        "lecturer_info",   "1.84 s"),
        ("When is the Algorithms exam?",    "exam_info",       "1.62 s"),
        ("Who teaches Database Systems?",   "lecturer_info",   "1.71 s"),
        ("Where is the CS department?",     "general_info",    "1.55 s"),
        ("Library opening hours",           "general_info",    "1.48 s"),
        ("Prof. Levi's office",             "office_location", "1.59 s"),
        ("Calculus 1 exam date",            "exam_info",       "1.67 s"),
        ("Dr. Ben-David's courses",         "lecturer_info",   "1.73 s"),
        ("Exam hall locations",             "exam_info",       "1.51 s"),
        ("How to register for courses?",    "general_info",    "1.44 s"),
    ]
    cw = [Inches(5.5), Inches(2.9), Inches(1.3), Inches(0.7)]
    cx = [Inches(0.5), Inches(6.1), Inches(9.1), Inches(10.55)]
    rh = Inches(0.43)
    y0 = Inches(1.55)

    for h, w2, x in zip(["Question","Intent","Time",""], cw, cx):
        r(s, x, y0, w2, rh, PANEL)
        r(s, x, y0, Pt(5), rh, CYAN)
        t(s, h, x+Inches(0.18), y0+Inches(0.06), w2, rh-Inches(0.1),
          sz=12, bold=True, c=CYAN)

    for ri, (q, intent, tm) in enumerate(qa):
        for cell, w2, x in zip([q, intent, tm, "✓"], cw, cx):
            y = y0 + (ri+1)*rh
            r(s, x, y, w2, rh, PANEL if ri%2==0 else DIM)
            c = CYAN if cell=="✓" else (BLUE if cw.index(w2)==1 else WHITE)
            t(s, cell, x+Inches(0.1), y+Inches(0.05), w2, rh-Inches(0.08),
              sz=11, c=c)

    t(s, "10/10  (100 %)   ·   Min 1.44 s   ·   Max 1.84 s   ·   Avg 1.61 s",
      Inches(0.5), Inches(6.35), Inches(12.3), Inches(0.42),
      sz=13, bold=True, c=CYAN, align=PP_ALIGN.CENTER)


def s12(p):                          # Struggles
    s = slide(p)
    hdr(s, "What I Struggled With", "Personal challenges during the project")

    data = [
        ("Understanding Intent Classification",
         ["Hard to decide the 6 categories",
          "Worried Claude would mis-classify",
          "Tested many question variations",
          "→ Solved: clear category names"]),
        ("Writing Tests Without Real API",
         ["Never used unittest.mock before",
          "Took time to understand patching",
          "Had to mock the Anthropic client",
          "→ Learned a new testing pattern"]),
        ("Defining the Fallback Exactly",
         ["When should it trigger?",
          "Too strict = bad UX for users",
          "Too loose = wrong answers",
          "→ Balanced with test iterations"]),
        ("Docker Multi-Stage Build",
         ["First attempt failed (wrong path)",
          "API key could not go in image",
          "Learned ENV vs. runtime vars",
          "→ Fixed with docker-compose"]),
    ]
    for i, (title, lines) in enumerate(data):
        x = Inches(0.5 + i*3.2)
        card(s, x, Inches(1.6), Inches(3.0), Inches(5.6), title, lines,
             accent=CYAN if i%2==0 else BLUE)


def s13(p):                          # Improvements
    s = slide(p)
    hdr(s, "How Would I Improve It?", "Future enhancements if the project continued")

    data = [
        ("Multi-Language",
         ["Auto-detect user language",
          "Reply in the same language",
          "→ More accessible"]),
        ("Live Database",
         ["Connect to real university API",
          "Live exam & room updates",
          "→ Actually useful"]),
        ("Conversation Memory",
         ["Remember previous messages",
          "More natural chat flow",
          "→ Better user experience"]),
        ("Cloud Deploy",
         ["Host on AWS / Render",
          "Add student authentication",
          "→ From prototype to product"]),
    ]
    for i, (title, lines) in enumerate(data):
        x = Inches(0.5 + i*3.2)
        card(s, x, Inches(1.6), Inches(3.0), Inches(5.6), title, lines,
             accent=CYAN if i%2==0 else BLUE)


def s14(p):                          # Infrastructure
    s = slide(p)
    hdr(s, "Stage D — Infrastructure", "Docker · GitHub · README  ·  10 pts")

    card(s, Inches(0.5),  Inches(1.6), Inches(3.9), Inches(5.55),
         "Docker",
         ["Multi-stage build",
          "Stage 1: install deps",
          "Stage 2: slim runtime",
          "Backend  → port 8000",
          "Frontend → port 8080"])

    card(s, Inches(4.55), Inches(1.6), Inches(3.9), Inches(5.55),
         "GitHub",
         ["Public repository",
          ".gitignore — key protected",
          "Full commit history",
          "24 files · 2 495 lines"],
         accent=BLUE)

    card(s, Inches(8.6),  Inches(1.6), Inches(4.2), Inches(5.55),
         "README",
         ["Architecture diagram",
          "Installation steps",
          "API reference + examples",
          "How to run tests",
          "Fallback explained"])


def s15(p):                          # Summary
    s = slide(p)
    r(s, Inches(0), Inches(0), W, Inches(0.08), CYAN)
    r(s, Inches(0), Inches(7.42), W, Inches(0.08), CYAN)
    hdr(s, "Summary", "Smart Campus Assistant — A complete, working AI product")

    cols = [
        ("Stage A", ["Full SRS", "UML Diagrams", "Edge Cases"]),
        ("Stage B", ["Backlog", "Daily Log", "Retrospective"]),
        ("Stage C", ["FastAPI + Claude", "6 Categories", "31 Tests  ✓"]),
        ("Stage D", ["Docker", "GitHub", "README"]),
    ]
    for i, (title, items) in enumerate(cols):
        x = Inches(0.5 + i*3.2)
        r(s, x, Inches(1.55), Inches(3.0), Inches(3.5), PANEL)
        r(s, x, Inches(1.55), Pt(5), Inches(3.5), CYAN if i%2==0 else BLUE)
        t(s, title, x+Inches(0.22), Inches(1.62), Inches(2.7), Inches(0.45),
          sz=16, bold=True, c=CYAN if i%2==0 else BLUE)
        r(s, x+Inches(0.22), Inches(2.1), Inches(2.65), Pt(1), DIM)
        bullets(s, ["›  "+it for it in items],
                x+Inches(0.22), Inches(2.2), Inches(2.65), Inches(2.7),
                sz=15, c=WHITE)

    t(s, "Thank You!   Any questions?",
      Inches(0.5), Inches(5.3), W, Inches(0.88),
      sz=40, bold=True, c=CYAN, align=PP_ALIGN.CENTER)
    t(s, "Sliman  ·  github.com/Sliman1012/smart-campus-assistant  ·  March 2026",
      Inches(0.5), Inches(6.3), W, Inches(0.42),
      sz=14, c=GRAY, align=PP_ALIGN.CENTER)


# ─── MAIN ─────────────────────────────────────────────────────────────────────

def main():
    p = prs()
    s01(p); s02(p); s03(p); s04(p); s05(p)
    s06(p); s07(p); s08(p); s09(p); s10(p)
    s11(p); s12(p); s13(p); s14(p); s15(p)

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "Smart_Campus_Assistant.pptx")
    try:
        p.save(out)
        print(f"Saved: {out}")
    except PermissionError:
        out2 = out.replace(".pptx", "_NEW.pptx")
        p.save(out2)
        print(f"Saved as: {out2}  (close the old file first)")


if __name__ == "__main__":
    main()
