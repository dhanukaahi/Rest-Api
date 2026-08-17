#!/usr/bin/env python3
"""Plain 5-minute academic slides. 36-word body rule. One diagram."""

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN, MSO_AUTO_SIZE
from pptx.oxml.ns import qn
from pptx.util import Inches, Pt, Emu
from lxml import etree

# Plain palette
BLACK = RGBColor(0x22, 0x22, 0x22)
GREY = RGBColor(0x44, 0x44, 0x44)
MID = RGBColor(0x66, 0x66, 0x66)
LINE = RGBColor(0x33, 0x33, 0x33)
PALE = RGBColor(0xF4, 0xF4, 0xF4)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
FILL = RGBColor(0xEF, 0xEF, 0xEF)

W, H = Inches(13.333), Inches(7.5)
FONT = "Calibri"
TOTAL = 10


def set_run(run, size, bold=False, color=BLACK, italic=False):
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.italic = italic
    run.font.color.rgb = color
    run.font.name = FONT
    rPr = run._r.get_or_add_rPr()
    for tag in ("a:latin", "a:ea"):
        el = rPr.find(qn(tag))
        if el is None:
            el = etree.SubElement(rPr, qn(tag))
        el.set("typeface", FONT)


def tb(slide, l, t, w, h, text, size=20, bold=False, color=BLACK,
       align=PP_ALIGN.LEFT, italic=False, anchor=MSO_ANCHOR.TOP):
    sh = slide.shapes.add_textbox(l, t, w, h)
    tf = sh.text_frame
    tf.word_wrap = True
    tf.auto_size = None
    try:
        tf._txBody.bodyPr.set(
            "anchor",
            {MSO_ANCHOR.TOP: "t", MSO_ANCHOR.MIDDLE: "ctr", MSO_ANCHOR.BOTTOM: "b"}[anchor],
        )
    except Exception:
        pass
    p = tf.paragraphs[0]
    p.alignment = align
    p.space_before = Pt(0)
    p.space_after = Pt(0)
    run = p.add_run()
    run.text = text
    set_run(run, size, bold, color, italic)
    return sh, tf


def add_line(tf, text, size=20, bold=False, color=BLACK, space_before=10, bullet=False):
    p = tf.add_paragraph()
    p.alignment = PP_ALIGN.LEFT
    p.space_before = Pt(space_before)
    p.space_after = Pt(4)
    p.line_spacing = 1.15
    run = p.add_run()
    run.text = ("•  " + text) if bullet else text
    set_run(run, size, bold, color)
    return p


def bullets(slide, l, t, w, h, items, size=22):
    """items: list of strings. First item is first paragraph."""
    sh = slide.shapes.add_textbox(l, t, w, h)
    tf = sh.text_frame
    tf.word_wrap = True
    tf.auto_size = None
    for i, item in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = PP_ALIGN.LEFT
        p.space_before = Pt(0 if i == 0 else 16)
        p.space_after = Pt(0)
        p.line_spacing = 1.2
        run = p.add_run()
        run.text = "•   " + item
        set_run(run, size, False, BLACK)
    return sh


def numbered(slide, l, t, w, h, items, size=22):
    sh = slide.shapes.add_textbox(l, t, w, h)
    tf = sh.text_frame
    tf.word_wrap = True
    for i, item in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = PP_ALIGN.LEFT
        p.space_before = Pt(0 if i == 0 else 16)
        p.space_after = Pt(0)
        p.line_spacing = 1.2
        run = p.add_run()
        run.text = f"{i + 1}.   {item}"
        set_run(run, size, False, BLACK)
    return sh


def title_block(slide, title, n):
    tb(slide, Inches(0.7), Inches(0.35), Inches(11.8), Inches(0.7),
       title, size=28, bold=True, color=BLACK, anchor=MSO_ANCHOR.MIDDLE)
    # thin rule
    rule = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, Inches(0.7), Inches(1.08), Inches(11.9), Pt(1.25)
    )
    rule.fill.solid()
    rule.fill.fore_color.rgb = BLACK
    rule.line.fill.background()
    tb(slide, Inches(12.15), Inches(7.15), Inches(0.85), Inches(0.25),
       f"{n} / {TOTAL}", size=11, color=MID, align=PP_ALIGN.RIGHT)


def rect(slide, l, t, w, h, fill=FILL, line=LINE, lw=1.25):
    s = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, l, t, w, h)
    s.fill.solid()
    s.fill.fore_color.rgb = fill
    s.line.color.rgb = line
    s.line.width = Pt(lw)
    return s


def label(shape, text, size=13, bold=True):
    tf = shape.text_frame
    tf.word_wrap = True
    try:
        tf._txBody.bodyPr.set("anchor", "ctr")
    except Exception:
        pass
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    p.space_before = Pt(0)
    p.space_after = Pt(0)
    p.clear()
    run = p.add_run()
    run.text = text
    set_run(run, size, bold, BLACK)
    return tf


def arrow(slide, l, t, w, h):
    s = slide.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, l, t, w, h)
    s.fill.solid()
    s.fill.fore_color.rgb = BLACK
    s.line.fill.background()
    return s


def notes(slide, text):
    slide.notes_slide.notes_text_frame.text = text


def count_words(*parts):
    return len(" ".join(parts).split())


prs = Presentation()
prs.slide_width = W
prs.slide_height = H
blank = prs.slide_layouts[6]


# =============================================================================
# 1. Title
# =============================================================================
s = prs.slides.add_slide(blank)
tb(s, Inches(0.7), Inches(2.15), Inches(12.0), Inches(1.3),
   "Organic food buying in urban and rural Sri Lanka",
   size=32, bold=True, anchor=MSO_ANCHOR.MIDDLE)
tb(s, Inches(0.7), Inches(3.5), Inches(12.0), Inches(0.5),
   "Conceptual framework and research methods",
   size=22, color=GREY)
tb(s, Inches(0.7), Inches(5.6), Inches(12.0), Inches(0.4),
   "University of Colombo  ·  5-minute presentation",
   size=16, color=MID)
notes(s, (
    "This talk covers two things only: the model that guides the study, and the method that will test it. "
    "The study asks why organic food buying differs between rural Sri Lanka and Colombo."
))


# =============================================================================
# 2. What explains organic buying  (24 words)
# =============================================================================
s = prs.slides.add_slide(blank)
title_block(s, "What explains organic buying?", 2)
items = [
    "Income — do richer households buy more?",          # 7
    "Values — security, tradition, care, and status",  # 7
    "Everyday decisions — attitude, others’ views, control",  # 7
]
# 7+7+7 = 21
bullets(s, Inches(0.7), Inches(1.55), Inches(11.8), Inches(4.5), items, size=24)
notes(s, (
    "Three ideas, used together. First, income: the usual claim that organic food is something richer people buy. "
    "Second, values: security, tradition, care for others, and status. Third, everyday decisions: what people think of organic food, "
    "what others expect, and how easy buying feels. Those three decision pieces form a plan to buy. "
    "I keep the theory names off the main bullets so the claim stays clear."
))


# =============================================================================
# 3. The model — the one diagram
# =============================================================================
s = prs.slides.add_slide(blank)
title_block(s, "The model", 3)

# Column headings
tb(s, Inches(0.55), Inches(1.22), Inches(3.3), Inches(0.28),
   "Starting points", size=13, bold=True, color=MID)
tb(s, Inches(4.55), Inches(1.22), Inches(3.1), Inches(0.28),
   "Everyday decisions", size=13, bold=True, color=MID)
tb(s, Inches(8.15), Inches(1.22), Inches(2.1), Inches(0.28),
   "Plan", size=13, bold=True, color=MID)
tb(s, Inches(10.55), Inches(1.22), Inches(2.3), Inches(0.28),
   "What we measure", size=13, bold=True, color=MID)

# IVs
ivs = [
    (Inches(1.58), "Income"),
    (Inches(2.05), "Security"),
    (Inches(2.52), "Tradition"),
    (Inches(2.99), "Benevolence"),
    (Inches(3.46), "Power / prestige"),
]
for y, txt in ivs:
    b = rect(s, Inches(0.55), y, Inches(3.15), Inches(0.42))
    label(b, txt, 14)

# Mediators
meds = [
    (Inches(1.58), "Attitude"),
    (Inches(2.42), "Social pressure"),
    (Inches(3.26), "Perceived control"),
]
for y, txt in meds:
    b = rect(s, Inches(4.45), y, Inches(3.15), Inches(0.70))
    label(b, txt, 15)

# Intention
b = rect(s, Inches(8.15), Inches(2.30), Inches(2.15), Inches(1.50))
label(b, "Plan\nto buy", 16)

# DV
b = rect(s, Inches(10.70), Inches(2.20), Inches(2.10), Inches(1.70))
label(b, "Organic buying\n\nhow often\n+ how much spent", 13)

# arrows
arrow(s, Inches(3.78), Inches(2.80), Inches(0.58), Inches(0.18))
arrow(s, Inches(7.68), Inches(2.95), Inches(0.40), Inches(0.18))
arrow(s, Inches(10.35), Inches(2.95), Inches(0.30), Inches(0.18))

# Barriers
barriers = ["Price", "Availability", "Certification", "Distrust"]
for i, name in enumerate(barriers):
    b = rect(s, Inches(0.55) + Inches(i * 3.15), Inches(4.22), Inches(2.95), Inches(0.55), WHITE)
    label(b, name, 16)

# Caption — 25 words
tb(s, Inches(0.55), Inches(5.18), Inches(12.2), Inches(1.4),
   "Income and values shape everyday decisions. Those decisions form a plan. "
   "The plan becomes buying unless price, access, labels, or distrust get in the way.",
   size=16, color=GREY)
notes(s, (
    "This is the only figure. On the left: income, plus four values — security, tradition, benevolence, and power or prestige. "
    "They feed three everyday decisions: attitude, social pressure, and perceived control. Those form a plan to buy. "
    "The plan should become organic buying, measured as how often people buy and how much they spend. "
    "Four things can break that last step: price, availability, certification, and distrust. "
    "That is the intention–behaviour gap, said in plain terms. Perceived control may also affect buying directly."
))


# =============================================================================
# 4. Why this model  (32 words)
# =============================================================================
s = prs.slides.add_slide(blank)
title_block(s, "Why this model", 4)
items = [
    "Income tests the ‘richer people buy organic’ claim",          # 8
    "Values test what people care about",                          # 6
    "Plans and barriers test why buying still fails",              # 8
    "Urban and rural answers may not be the same",                 # 9
]
# 8+6+8+9 = 31
bullets(s, Inches(0.7), Inches(1.55), Inches(11.8), Inches(5.0), items, size=24)
notes(s, (
    "The research question is comparative: why organic buying differs between urban and rural Sri Lanka. "
    "Income tests whether the gap is mainly about wealth. Values test whether it is about what people care about. "
    "The plan-to-buy path tests everyday decisions. The four barriers test when a plan fails. "
    "If paths differ between Colombo and the rural districts, that is a finding, not a nuisance."
))


# =============================================================================
# 5. What is new  (33 words)
# =============================================================================
s = prs.slides.add_slide(blank)
title_block(s, "What is new", 5)
items = [
    "Income, values, and planned behaviour in one model",          # 8
    "Rural districts, not only Colombo",                           # 5
    "Barriers as reasons a plan does not become buying",           # 10
    "The same model compared across places",                       # 7
]
# 8+5+10+7 = 30
bullets(s, Inches(0.7), Inches(1.55), Inches(11.8), Inches(5.0), items, size=24)
notes(s, (
    "Most organic-food studies pick one theory. This study puts income, values, and planned behaviour in the same model. "
    "Sri Lankan evidence is mostly urban; seven rural districts sit against Colombo on purpose. "
    "Buying is measured as frequency and spend. Barriers are not just extra causes — they are tested as the reason a plan fails. "
    "Group comparison uses the same model, not only average scores."
))


# =============================================================================
# 6. Research approach  (32 words)
# =============================================================================
s = prs.slides.add_slide(blank)
title_block(s, "Research approach", 6)
items = [
    "The model is tested with numbers",                            # 6
    "Main tool: a structured survey",                              # 5
    "Built to compare groups, not to tell one person’s story",     # 12
    "Short interviews later only if the numbers need explaining",  # 10
]
# 6+5+12+10 = 33
bullets(s, Inches(0.7), Inches(1.55), Inches(11.8), Inches(5.0), items, size=24)
notes(s, (
    "The study treats the ideas as things we can measure and test. The main method is a survey, because the question is a comparison. "
    "A small set of interviews can describe attitude well, but cannot compare latent ideas across eight places. "
    "If the numbers later surprise us, a short follow-up of interviews is allowed. It is not the main design."
))


# =============================================================================
# 7. Where, who, how many  (34 words)
# =============================================================================
s = prs.slides.add_slide(blank)
title_block(s, "Where, who, and how many", 7)
items = [
    "Food buyers for the household, aged 18 or over",              # 9
    "Seven rural districts, plus Colombo as the city comparison",  # 10
    "1,000 people — 100 in each rural district, 300 in Colombo",   # 12
]
# 9+10+12 = 31
bullets(s, Inches(0.7), Inches(1.55), Inches(11.8), Inches(3.2), items, size=24)
tb(s, Inches(0.7), Inches(5.15), Inches(11.8), Inches(0.9),
   "Hambantota   ·   Ampara   ·   Monaragala   ·   Trincomalee   ·   Kurunegala   ·   Matale   ·   Nuwara Eliya   ·   Colombo",
   size=16, color=MID)
notes(s, (
    "The unit is the household. The person we ask is the one who decides what food to buy, aged eighteen or over. "
    "Seven rural districts are set against Colombo, the most developed organic market. "
    "One thousand people: one hundred in each rural district, three hundred in Colombo."
))


# =============================================================================
# 8. Why this sample  (33 words)
# =============================================================================
s = prs.slides.add_slide(blank)
title_block(s, "Why 1,000 people", 8)
items = [
    "A simple survey needs about 384 people",                      # 7
    "This clustered design needs about 580 to 770",                # 9
    "1,000 is enough to compare districts",                        # 7
    "300 in Colombo because few people buy organic (~19 in 100)",  # 12
]
# 7+9+7+12 = 35
bullets(s, Inches(0.7), Inches(1.55), Inches(11.8), Inches(5.0), items, size=24)
notes(s, (
    "Cochran’s usual minimum is about 384 at 95 percent confidence. Cluster sampling inflates that to about 580 to 770. "
    "One thousand still sits above that, and lets us compare districts and rural versus urban. "
    "Colombo is tripled because earlier urban work found only about 19 percent active organic buyers. "
    "One hundred Colombo cases would give about 19 buyers — too few. Three hundred gives about 57, which is enough to study actual buying, not only plans."
))


# =============================================================================
# 9. How people are chosen  (27 words)
# =============================================================================
s = prs.slides.add_slide(blank)
title_block(s, "How people are chosen", 9)
items = [
    "Districts chosen to test the idea",                           # 6
    "Then random local divisions — 5 rural; 15 in Colombo",           # 9
    "Two villages in each division",                               # 5
    "Ten households in each village",                              # 5
]
# 6+10+5+5 = 26
numbered(s, Inches(0.7), Inches(1.55), Inches(11.8), Inches(5.0), items, size=24)
notes(s, (
    "Districts are chosen on purpose because they are the most useful test of the idea. "
    "Inside districts, chance is used to cut selection bias: random Grama Niladhari divisions, then two villages each, then ten households. "
    "That gives 700 rural people and 300 in Colombo. We start with the GN officer for the household list, visit in daytime, "
    "and first ask who decides the food buying."
))


# =============================================================================
# 10. Collecting data, analysis, ethics  (36 words)
# =============================================================================
s = prs.slides.add_slide(blank)
title_block(s, "Data, analysis, and care for people", 10)
items = [
    "Questionnaire in English, Sinhala, and Tamil; 40-person pilot",  # 9
    "Describe buying, then test the model across places",             # 9
    "Consent in three languages; answers have no names",              # 9
    "Limits: memory, chosen districts, one point in time",            # 9
]
# 9+9+9+9 = 36
bullets(s, Inches(0.7), Inches(1.55), Inches(11.8), Inches(5.0), items, size=24)
notes(s, (
    "The form is written in English, then translated into Sinhala and Tamil. The buyer fills it in. One field worker per district is briefed; I will spot-check the field. "
    "A pilot of about 40 people checks that the wording works. "
    "Analysis has two steps. SPSS: screening, simple comparisons, and tests across the eight places. "
    "AMOS: the full model, including whether barriers weaken the plan-to-buy path, compared across rural zones and Colombo. "
    "Ethics approval will be sought. Consent is written, in three languages. No names. "
    "Limits are plain: people may overstate buying; districts are not a national map; one survey cannot show change over time."
))


out = "/workspace/presentation/Organic_Consumption_Framework_and_Methodology.pptx"
prs.save(out)
print("Wrote", out, "slides", len(prs.slides))

# Word-count audit (body bullets only)
print("\nBody word counts (bullets / caption, excluding titles):")
bodies = {
    2: items if False else [
        "Income — do richer households buy more?",
        "Values — security, tradition, care, and status",
        "Everyday decisions — attitude, others’ views, control",
    ],
}
# manual print from known lists
audit = [
    (2, ["Income — do richer households buy more?",
         "Values — security, tradition, care, and status",
         "Everyday decisions — attitude, others’ views, control"]),
    (3, ["Income and values shape everyday decisions. Those decisions form a plan. "
         "The plan becomes buying unless price, access, labels, or distrust get in the way."]),
    (4, ["Income tests the ‘richer people buy organic’ claim",
         "Values test what people care about",
         "Plans and barriers test why buying still fails",
         "Urban and rural answers may not be the same"]),
    (5, ["Income, values, and planned behaviour in one model",
         "Rural districts, not only Colombo",
         "Barriers as reasons a plan does not become buying",
         "The same model compared across places"]),
    (6, ["The model is tested with numbers",
         "Main tool: a structured survey",
         "Built to compare groups, not to tell one person’s story",
         "Short interviews later only if the numbers need explaining"]),
    (7, ["Food buyers for the household, aged 18 or over",
         "Seven rural districts, plus Colombo as the city comparison",
         "1,000 people — 100 in each rural district, 300 in Colombo"]),
    (8, ["A simple survey needs about 384 people",
         "This clustered design needs about 580 to 770",
         "1,000 is enough to compare districts",
         "300 in Colombo because few people buy organic (~19 in 100)"]),
    (9, ["Districts chosen to test the idea",
         "Then random local divisions — 5 rural; 15 in Colombo",
         "Two villages in each division",
         "Ten households in each village"]),
    (10, ["Questionnaire in English, Sinhala, and Tamil; 40-person pilot",
          "Describe buying, then test the model across places",
          "Consent in three languages; answers have no names",
          "Limits: memory, chosen districts, one point in time"]),
]
for n, lines in audit:
    wc = len(" ".join(lines).replace("—", " ").replace("–", " ").split())
    flag = "OK" if wc <= 36 else "OVER"
    print(f"  slide {n:2d}: {wc:2d} words  {flag}")
