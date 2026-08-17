#!/usr/bin/env python3
"""Build a 5-minute academic PowerPoint on conceptual framework and methodology."""

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import nsmap, qn
from pptx.util import Emu, Inches, Pt
from lxml import etree

# --- Palette ---
FOREST = RGBColor(0x1B, 0x43, 0x32)
DEEP = RGBColor(0x2D, 0x6A, 0x4F)
SAGE = RGBColor(0x40, 0x91, 0x6C)
MINT = RGBColor(0xD8, 0xF3, 0xDC)
CREAM = RGBColor(0xF7, 0xF3, 0xEB)
IVORY = RGBColor(0xFF, 0xFC, 0xF7)
CHAR = RGBColor(0x1D, 0x2B, 0x2A)
SLATE = RGBColor(0x4A, 0x5D, 0x5C)
GOLD = RGBColor(0xC4, 0x8B, 0x2F)
GOLD_SOFT = RGBColor(0xF3, 0xE6, 0xC5)
NAVY = RGBColor(0x1B, 0x3A, 0x4B)
TEAL = RGBColor(0x0E, 0x6B, 0x6A)
TERR = RGBColor(0xB8, 0x56, 0x2A)
TERR_SOFT = RGBColor(0xFA, 0xE5, 0xD8)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
LINE = RGBColor(0xC9, 0xD4, 0xCE)
MUTED = RGBColor(0x6B, 0x7C, 0x7A)

W, H = Inches(13.333), Inches(7.5)
FONT = "Calibri"


def set_run(run, size, bold=False, color=CHAR, italic=False, name=FONT):
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.italic = italic
    run.font.color.rgb = color
    run.font.name = name
    rPr = run._r.get_or_add_rPr()
    ea = rPr.find(qn("a:ea"))
    if ea is None:
        ea = etree.SubElement(rPr, qn("a:ea"))
    ea.set("typeface", name)
    latin = rPr.find(qn("a:latin"))
    if latin is None:
        latin = etree.SubElement(rPr, qn("a:latin"))
    latin.set("typeface", name)


def fill_shape(shape, color):
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    shape.line.fill.background()


def fill_line(shape, color, pt=1.0):
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    shape.line.color.rgb = color
    shape.line.width = Pt(pt)


def box(slide, l, t, w, h, fill, line=None, lw=1.0):
    s = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, l, t, w, h)
    s.adjustments[0] = 0.08
    s.fill.solid()
    s.fill.fore_color.rgb = fill
    if line is None:
        s.line.fill.background()
    else:
        s.line.color.rgb = line
        s.line.width = Pt(lw)
    return s


def rect(slide, l, t, w, h, fill):
    s = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, l, t, w, h)
    fill_shape(s, fill)
    return s


def tb(slide, l, t, w, h, text, size=14, bold=False, color=CHAR, align=PP_ALIGN.LEFT,
       italic=False, anchor=MSO_ANCHOR.TOP, wrap=True):
    sh = slide.shapes.add_textbox(l, t, w, h)
    tf = sh.text_frame
    tf.word_wrap = wrap
    tf.auto_size = None
    try:
        tf._txBody.bodyPr.set("anchor", {MSO_ANCHOR.TOP: "t", MSO_ANCHOR.MIDDLE: "ctr",
                                         MSO_ANCHOR.BOTTOM: "b"}[anchor])
    except Exception:
        pass
    p = tf.paragraphs[0]
    p.alignment = align
    p.space_before = Pt(0)
    p.space_after = Pt(0)
    run = p.add_run()
    run.text = text
    set_run(run, size, bold, color, italic)
    return sh


def shape_text(shape, text, size=11, bold=False, color=WHITE, align=PP_ALIGN.CENTER,
               italic=False, anchor=MSO_ANCHOR.MIDDLE):
    tf = shape.text_frame
    tf.word_wrap = True
    tf.auto_size = None
    try:
        tf._txBody.bodyPr.set("anchor", {MSO_ANCHOR.TOP: "t", MSO_ANCHOR.MIDDLE: "ctr",
                                         MSO_ANCHOR.BOTTOM: "b"}[anchor])
    except Exception:
        pass
    p = tf.paragraphs[0]
    p.alignment = align
    p.space_before = Pt(0)
    p.space_after = Pt(0)
    # clear existing
    p.clear()
    run = p.add_run()
    run.text = text
    set_run(run, size, bold, color, italic)
    return tf


def add_para(tf, text, size=12, bold=False, color=CHAR, align=PP_ALIGN.LEFT,
             italic=False, space_before=4, space_after=2, bullet=False):
    p = tf.add_paragraph()
    p.alignment = align
    p.space_before = Pt(space_before)
    p.space_after = Pt(space_after)
    if bullet:
        p.level = 0
    run = p.add_run()
    run.text = text
    set_run(run, size, bold, color, italic)
    return p


def footer(slide, n, total=8):
    rect(slide, 0, Inches(7.28), W, Inches(0.22), FOREST)
    tb(slide, Inches(0.4), Inches(7.28), Inches(10), Inches(0.22),
       "Urban–Rural Organic Food Consumption in Sri Lanka  ·  Conceptual Framework & Methodology",
       size=9, color=MINT, anchor=MSO_ANCHOR.MIDDLE)
    tb(slide, Inches(11.4), Inches(7.28), Inches(1.5), Inches(0.22),
       f"{n}  /  {total}", size=9, color=WHITE, align=PP_ALIGN.RIGHT, anchor=MSO_ANCHOR.MIDDLE)


def header_bar(slide, kicker, title):
    rect(slide, 0, 0, W, Inches(0.08), GOLD)
    rect(slide, 0, Inches(0.08), W, Inches(0.92), FOREST)
    tb(slide, Inches(0.45), Inches(0.12), Inches(12.4), Inches(0.26),
       kicker.upper(), size=11, bold=True, color=GOLD, anchor=MSO_ANCHOR.MIDDLE)
    tb(slide, Inches(0.45), Inches(0.40), Inches(12.4), Inches(0.50),
       title, size=22, bold=True, color=WHITE, anchor=MSO_ANCHOR.MIDDLE)


def notes(slide, text):
    slide.notes_slide.notes_text_frame.text = text


def chevron_arrow(slide, l, t, w, h, fill):
    s = slide.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, l, t, w, h)
    fill_shape(s, fill)
    return s


def down_arrow(slide, l, t, w, h, fill):
    s = slide.shapes.add_shape(MSO_SHAPE.DOWN_ARROW, l, t, w, h)
    fill_shape(s, fill)
    return s


def bg(slide, color=CREAM):
    fill = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, W, H)
    fill_shape(fill, color)
    # send to back
    spTree = slide.shapes._spTree
    sp = fill._element
    spTree.remove(sp)
    spTree.insert(2, sp)


def card(slide, l, t, w, h, accent, title, body, title_size=13, body_size=11):
    s = box(slide, l, t, w, h, WHITE, LINE, 0.75)
    bar = rect(slide, l, t, Inches(0.09), h, accent)
    tb(slide, l + Inches(0.22), t + Inches(0.10), w - Inches(0.32), Inches(0.32),
       title, size=title_size, bold=True, color=FOREST)
    sh = slide.shapes.add_textbox(l + Inches(0.22), t + Inches(0.42), w - Inches(0.32), h - Inches(0.52))
    tf = sh.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.space_before = Pt(0)
    p.space_after = Pt(0)
    run = p.add_run()
    run.text = body
    set_run(run, body_size, False, SLATE)
    return s


# =============================================================================
prs = Presentation()
prs.slide_width = W
prs.slide_height = H
blank = prs.slide_layouts[6]


# -----------------------------------------------------------------------------
# SLIDE 1 — Title
# -----------------------------------------------------------------------------
s = prs.slides.add_slide(blank)
bg(s, FOREST)
rect(s, 0, 0, Inches(0.18), H, GOLD)
rect(s, 0, Inches(6.85), W, Inches(0.65), RGBColor(0x14, 0x32, 0x26))

tb(s, Inches(0.7), Inches(1.15), Inches(11.8), Inches(0.35),
   "DOCTORAL RESEARCH PROPOSAL  ·  5-MINUTE PRESENTATION",
   size=13, bold=True, color=GOLD)

tb(s, Inches(0.7), Inches(1.65), Inches(11.8), Inches(1.6),
   "Conceptual Framework &\nResearch Methodology",
   size=40, bold=True, color=WHITE)

tb(s, Inches(0.7), Inches(3.45), Inches(11.8), Inches(0.9),
   "An augmented Theory of Planned Behaviour model of organic food consumption\nacross urban and rural Sri Lanka",
   size=18, color=MINT)

# theory chips
chips = [
    (Inches(0.7), "EKC  ·  Income"),
    (Inches(3.35), "Schwartz Values"),
    (Inches(6.15), "TPB  ·  Attitude–Norms–PBC"),
    (Inches(9.55), "Barriers as Moderators"),
]
for x, label in chips:
    sh = box(s, x, Inches(4.7), Inches(2.45), Inches(0.48), RGBColor(0x24, 0x5A, 0x45), GOLD, 1.0)
    shape_text(sh, label, 12, True, GOLD)

tb(s, Inches(0.7), Inches(5.45), Inches(11.8), Inches(0.7),
   "Dependent variable: Organic consumption  —  operationalised as purchase frequency and amount spent\n"
   "Setting: Seven rural districts + Colombo as urban comparator  ·  n = 1,000",
   size=14, color=RGBColor(0xB7, 0xD4, 0xC6))

tb(s, Inches(0.7), Inches(6.95), Inches(12), Inches(0.4),
   "University of Colombo  ·  Faculty of Graduate Studies",
   size=13, color=MINT, anchor=MSO_ANCHOR.MIDDLE)

notes(s, (
    "In five minutes I will present the conceptual framework and the methodology. The study models "
    "organic food consumption in urban and rural Sri Lanka by integrating the Environmental Kuznets "
    "Curve, Schwartz Value Theory, and the Theory of Planned Behaviour. Price, availability, "
    "certification and distrust moderate the intention–behaviour gap. I then justify a quantitative, "
    "multi-stage survey of one thousand household food-purchase decision-makers."
))


# -----------------------------------------------------------------------------
# SLIDE 2 — Theoretical lens
# -----------------------------------------------------------------------------
s = prs.slides.add_slide(blank)
bg(s)
header_bar(s, "Conceptual framework  /  theoretical lens",
           "Three complementary theories, one testable model")
footer(s, 2)

intro = (
    "No single theory can explain why organic consumption (OC) differs between affluent urban markets "
    "and rural Sri Lanka. The study therefore stacks three lenses: income (EKC), values (SVT), and "
    "reasoned action (TPB), with perceptual barriers as the boundary condition of behaviour."
)
tb(s, Inches(0.45), Inches(1.15), Inches(12.4), Inches(0.7), intro, size=14, color=SLATE)

# three theory cards
theories = [
    (Inches(0.45), TEAL, "01  Environmental Kuznets Curve",
     "Income as the structural driver",
     "EKC predicts that environmental concern — and by extension OC — rises with affluence after a turning point.\n\n"
     "Independent variable: household income.\n\n"
     "This is the urban ‘affluence assumption’ the study puts to a rural test: if OC is mainly an income story, "
     "Colombo should dominate; if not, values and TPB must do the explanatory work."),
    (Inches(4.55), GOLD, "02  Schwartz Value Theory",
     "Security · Tradition · Benevolence · Power",
     "SVT supplies the motivational content that income cannot. Four value types are modelled as distal IVs:\n\n"
     "• Security & Tradition — conservation\n"
     "• Benevolence — self-transcendence\n"
     "• Power / prestige — self-enhancement\n\n"
     "Values are hypothesised to shape attitude, norms and PBC, and thereby intention."),
    (Inches(8.65), NAVY, "03  Theory of Planned Behaviour",
     "Attitude · Subjective norms · PBC",
     "TPB is the proximal mechanism. Attitude, subjective norms and perceived behavioural control form intention; "
     "intention, and PBC, predict behaviour.\n\n"
     "DV — Organic consumption:\n"
     "• frequency of organic purchase\n"
     "• amount spent on organic food\n\n"
     "This dual operationalisation captures both habit and economic commitment."),
]
for x, accent, title, sub, body in theories:
    box(s, x, Inches(1.95), Inches(3.95), Inches(4.95), WHITE, LINE, 0.75)
    rect(s, x, Inches(1.95), Inches(3.95), Inches(0.10), accent)
    tb(s, x + Inches(0.2), Inches(2.12), Inches(3.55), Inches(0.58), title, size=15, bold=True, color=FOREST)
    tb(s, x + Inches(0.2), Inches(2.70), Inches(3.55), Inches(0.36), sub, size=13, italic=True, color=accent)
    tb(s, x + Inches(0.2), Inches(3.12), Inches(3.55), Inches(3.55), body, size=12, color=SLATE)

notes(s, (
    "Three theories do different jobs. The Kuznets curve treats income as the structural driver — the "
    "urban affluence assumption. Schwartz supplies four values: security, tradition, benevolence, and "
    "power or prestige, which should shape the TPB constructs. TPB is the proximal engine: attitude, "
    "norms and perceived control form intention, and intention plus PBC predict behaviour. Organic "
    "consumption is measured as frequency and amount spent — habit and wallet. The stacked model is "
    "built for a statistical urban–rural comparison that qualitative designs cannot deliver."
))


# -----------------------------------------------------------------------------
# SLIDE 3 — Conceptual model diagram
# -----------------------------------------------------------------------------
s = prs.slides.add_slide(blank)
bg(s)
header_bar(s, "Conceptual framework  /  hypothesised relationships",
           "From distal drivers to organic consumption — with barriers as moderators")
footer(s, 3)

# column labels
tb(s, Inches(0.4), Inches(1.10), Inches(3.2), Inches(0.24),
   "DISTAL INDEPENDENT VARIABLES", size=10, bold=True, color=GOLD)
tb(s, Inches(4.10), Inches(1.10), Inches(3.2), Inches(0.24),
   "TPB MEDIATORS  (proximal)", size=10, bold=True, color=NAVY)
tb(s, Inches(7.80), Inches(1.10), Inches(2.3), Inches(0.24),
   "INTENTION", size=10, bold=True, color=TEAL)
tb(s, Inches(10.35), Inches(1.10), Inches(2.55), Inches(0.24),
   "DEPENDENT VARIABLE", size=10, bold=True, color=DEEP)

# --- Distal IVs (ends ~4.22) ---
ekc = box(s, Inches(0.4), Inches(1.38), Inches(3.25), Inches(0.70), TEAL)
shape_text(ekc, "INCOME   ·   Environmental Kuznets Curve", 12, True, WHITE)

svt_h = box(s, Inches(0.4), Inches(2.16), Inches(3.25), Inches(0.32), GOLD)
shape_text(svt_h, "SCHWARTZ VALUE THEORY", 11, True, WHITE)

vals = [
    ("Security", "conservation"),
    ("Tradition", "conservation"),
    ("Benevolence", "self-transcendence"),
    ("Power / prestige", "self-enhancement"),
]
for i, (name, tag) in enumerate(vals):
    y = Inches(2.54) + Inches(i * 0.42)
    sh = box(s, Inches(0.4), y, Inches(3.25), Inches(0.38), GOLD_SOFT, GOLD, 0.9)
    shape_text(sh, f"{name}   ·   {tag}", 12, True, RGBColor(0x6B, 0x4A, 0x12))

# --- TPB mediators ---
tpb_items = [
    (Inches(1.38), "Attitude", "evaluation of organic food"),
    (Inches(2.12), "Subjective norms", "social pressure to buy organic"),
    (Inches(2.86), "PBC", "perceived ease / control"),
]
for y, name, tag in tpb_items:
    sh = box(s, Inches(4.10), y, Inches(3.20), Inches(0.66), NAVY)
    shape_text(sh, f"{name}\n{tag}", 13, True, WHITE)

# --- Intention ---
intent = box(s, Inches(7.80), Inches(2.00), Inches(2.20), Inches(1.55), TEAL)
shape_text(intent, "Intention\nto consume\norganic food", 14, True, WHITE)

# --- DV ---
dv = box(s, Inches(10.40), Inches(1.80), Inches(2.50), Inches(1.75), DEEP)
shape_text(dv, "ORGANIC CONSUMPTION\nFrequency  +  Amount spent", 13, True, WHITE)

# arrows
chevron_arrow(s, Inches(3.70), Inches(1.60), Inches(0.34), Inches(0.20), SAGE)
chevron_arrow(s, Inches(3.70), Inches(2.48), Inches(0.34), Inches(0.20), SAGE)
chevron_arrow(s, Inches(3.70), Inches(3.32), Inches(0.34), Inches(0.20), SAGE)
chevron_arrow(s, Inches(7.36), Inches(2.65), Inches(0.38), Inches(0.22), SAGE)
chevron_arrow(s, Inches(10.05), Inches(2.55), Inches(0.30), Inches(0.22), SAGE)

# PBC direct path — sits fully below the DV box (DV ends ~3.55)
pbc_direct = box(s, Inches(4.10), Inches(3.62), Inches(8.80), Inches(0.34), MINT, SAGE, 0.8)
shape_text(pbc_direct, "PBC also → behaviour directly  (Ajzen: control affects action, not only via intention)",
           11, False, FOREST)

# Moderators band
mod = box(s, Inches(0.4), Inches(4.38), Inches(12.50), Inches(1.62), WHITE, TERR, 1.5)
rect(s, Inches(0.4), Inches(4.38), Inches(0.12), Inches(1.62), TERR)
tb(s, Inches(0.70), Inches(4.44), Inches(12.00), Inches(0.28),
   "MODERATORS of intention → behaviour    (theorising the intention–behaviour gap)",
   size=13, bold=True, color=TERR)

mods = [
    ("Price", "Perceived cost barrier"),
    ("Availability", "Access / supply constraint"),
    ("Certification", "Label trust & authenticity"),
    ("Distrust", "Scepticism toward organic claims"),
]
for i, (name, tag) in enumerate(mods):
    x = Inches(0.70) + Inches(i * 3.10)
    sh = box(s, x, Inches(4.78), Inches(2.90), Inches(1.05), TERR_SOFT, TERR, 0.8)
    shape_text(sh, f"{name}\n{tag}", 13, True, RGBColor(0x6B, 0x2E, 0x12))

# Core hypothesis strip
hyp = box(s, Inches(0.4), Inches(6.10), Inches(12.50), Inches(0.95), FOREST)
shape_text(
    hyp,
    "Core hypothesis:  Income (EKC) and values (security, tradition, benevolence, power/prestige) shape attitude, "
    "norms and PBC; these form intention; intention (and PBC) predict organic consumption (frequency + spend).\n"
    "Price, availability, certification and distrust weaken the intention–behaviour path. Path strengths differ "
    "between rural Sri Lanka and Colombo.",
    13, False, WHITE,
)

notes(s, (
    "Here is the model. Income from the Kuznets curve and four Schwartz values — security, tradition, "
    "benevolence, and power or prestige — are the distal independent variables. They feed attitude, "
    "subjective norms, and perceived behavioural control. Those three form intention, which predicts "
    "organic consumption, measured as frequency and amount spent. PBC also has a direct path to behaviour. "
    "Four barriers — price, availability, certification, and distrust — moderate intention to behaviour. "
    "That is the intention–behaviour gap. In one sentence: values and TPB, bounded by these barriers, "
    "should explain organic consumption beyond income alone, and those paths should differ between "
    "rural districts and Colombo."
))


# -----------------------------------------------------------------------------
# SLIDE 4 — RQs, mechanisms, novelty
# -----------------------------------------------------------------------------
s = prs.slides.add_slide(blank)
bg(s)
header_bar(s, "Conceptual framework  /  answering the research questions",
           "How the theory works — and where the novelty sits")
footer(s, 4)

# left: mechanisms
box(s, Inches(0.4), Inches(1.18), Inches(6.35), Inches(5.85), WHITE, LINE, 0.75)
rect(s, Inches(0.4), Inches(1.18), Inches(6.35), Inches(0.48), DEEP)
tb(s, Inches(0.6), Inches(1.22), Inches(6.0), Inches(0.42),
   "Mechanisms that answer the research questions", size=15, bold=True, color=WHITE, anchor=MSO_ANCHOR.MIDDLE)

mechs = [
    ("RQ logic: Why do urban and rural OC differ?",
     "EKC tests whether the gap is an income/affluence story. SVT tests whether it is a values story. "
     "TPB tests whether it is a reasoned-action story. Multi-group SEM compares path strengths."),
    ("From values and income → TPB constructs",
     "Security and tradition may raise or suppress OC depending on whether ‘organic’ is read as risk-reduction "
     "or as a break with customary foodways. Benevolence should support pro-social/pro-environmental attitude. "
     "Power/prestige may drive status-based OC in Colombo but not in rural markets. Income is expected to lift "
     "PBC (affordability) more than attitude."),
    ("From TPB → intention → OC",
     "Attitude, norms and PBC form intention; intention and PBC predict frequency and spend. This is the "
     "core TPB engine that lets the study measure latent constructs comparably across sites."),
    ("Barriers as boundary conditions, not mere antecedents",
     "Price, availability, certification and distrust are modelled as moderators of intention → behaviour. "
     "High intention can fail to become OC where these barriers are strong — the theoretical account of the "
     "intention–behaviour gap, and the reason Colombo is oversampled."),
]
y = Inches(1.78)
for title, body in mechs:
    tb(s, Inches(0.65), y, Inches(5.9), Inches(0.32), title, size=13, bold=True, color=FOREST)
    tb(s, Inches(0.65), y + Inches(0.30), Inches(5.9), Inches(0.85), body, size=12, color=SLATE)
    y += Inches(1.22)

# right: novelty
box(s, Inches(6.95), Inches(1.18), Inches(5.95), Inches(5.85), WHITE, GOLD, 1.25)
rect(s, Inches(6.95), Inches(1.18), Inches(5.95), Inches(0.48), GOLD)
tb(s, Inches(7.15), Inches(1.22), Inches(5.55), Inches(0.42),
   "Derived novelty", size=15, bold=True, color=WHITE, anchor=MSO_ANCHOR.MIDDLE)

nov = [
    ("01", "First integration of EKC + SVT + TPB in a single OC model, rather than treating affluence, values and reasoned action as rival one-theory explanations."),
    ("02", "Moves the Sri Lankan OC literature beyond urban samples by placing seven rural districts against Colombo as a deliberate urban comparator."),
    ("03", "Tests the affluence assumption empirically: if EKC income dominates, rural OC should track income; if not, values and TPB explain the residual."),
    ("04", "Dual operationalisation of OC — frequency and amount spent — so the DV is both behavioural and economic."),
    ("05", "Perceptual barriers modelled as moderators of the intention–behaviour path, not only as direct predictors — a stricter test of the I–B gap."),
    ("06", "Multi-group SEM across agro-climatic zones plus Colombo, enabling statistical comparison of the same latent structure, not just mean differences."),
]
y = Inches(1.80)
for num, text in nov:
    nbox = box(s, Inches(7.2), y, Inches(0.42), Inches(0.42), GOLD)
    shape_text(nbox, num, 11, True, WHITE)
    tb(s, Inches(7.75), y - Inches(0.04), Inches(4.9), Inches(0.78), text, size=12, color=SLATE)
    y += Inches(0.82)

notes(s, (
    "The theory answers a comparative question: why organic consumption differs between urban and rural "
    "Sri Lanka. Income tests affluence; values test motivation; TPB tests reasoned action; the four "
    "barriers test when intention fails. Novelty follows from that architecture: EKC, Schwartz and TPB "
    "in one model; seven rural districts against Colombo; frequency and spend as the dependent variable; "
    "barriers as moderators of the intention–behaviour gap; and multi-group SEM so urban–rural contrast "
    "is a test of path invariance, not only of mean scores."
))


# -----------------------------------------------------------------------------
# SLIDE 5 — Methodological foundation
# -----------------------------------------------------------------------------
s = prs.slides.add_slide(blank)
bg(s)
header_bar(s, "Research methodology  /  philosophical & design choices",
           "Positivist test of an interpretively informed model")
footer(s, 5)

# alignment banner
ban = box(s, Inches(0.4), Inches(1.15), Inches(12.5), Inches(0.72), MINT, SAGE, 0.8)
shape_text(
    ban,
    "Alignment: comparative urban–rural questions need standardised latent measures and group comparison — "
    "hence a quantitative survey and SEM. Interviews alone cannot support generalisable district and strata tests.",
    13, False, FOREST,
)

items = [
    (FOREST, "Ontology", "Objective reality of constructs\n(attitude, values, OC)"),
    (DEEP, "Epistemology", "Positivist testing of\nhypothesised relationships"),
    (TEAL, "Approach", "Quantitative-first;\nconstructs informed by\ninterpretivist literature"),
    (NAVY, "Design", "Cross-sectional survey;\nexplanatory sequential\nqualitative follow-up optional"),
    (GOLD, "Strategy", "Theory-testing;\nmulti-group comparison"),
    (TERR, "Acknowledged alternative", "Pragmatism / mixed methods\nif SEM results require\nqualitative explanation"),
]
for i, (accent, title, body) in enumerate(items):
    col = i % 3
    row = i // 3
    x = Inches(0.4) + Inches(col * 4.2)
    y = Inches(2.05) + Inches(row * 1.55)
    box(s, x, y, Inches(4.0), Inches(1.42), WHITE, LINE, 0.75)
    rect(s, x, y, Inches(0.10), Inches(1.42), accent)
    tb(s, x + Inches(0.28), y + Inches(0.12), Inches(3.55), Inches(0.32), title, size=14, bold=True, color=FOREST)
    tb(s, x + Inches(0.28), y + Inches(0.48), Inches(3.55), Inches(0.82), body, size=13, color=SLATE)

# justification strip
box(s, Inches(0.4), Inches(5.25), Inches(12.5), Inches(1.78), WHITE, LINE, 0.75)
tb(s, Inches(0.6), Inches(5.38), Inches(12.1), Inches(0.32),
   "Why quantitative — and why not qualitative as the primary design", size=14, bold=True, color=FOREST)
tb(s, Inches(0.6), Inches(5.75), Inches(12.1), Inches(1.12),
   "Much OC research is qualitative. Cheah and Aigbogyn (2022), for example, interviewed 22 urban Malaysians and generated rich "
   "accounts of positive attitude — but could not measure latent constructs across groups or support generalisable urban–rural "
   "comparisons. By contrast, augmented TPB studies in Zimbabwe, India and Turkey (Khan et al., 2023; Dangaiso et al., 2023; "
   "Arya et al., 2024; Aydogdu & Kaya, 2020) use quantitative models to test multiple theorised paths at once. Because this study "
   "likewise places EKC, SVT and TPB in one model of urban–rural OC, a standardised questionnaire and SEM are the design that "
   "matches the research questions, the intended contribution, and the need for statistically defensible group comparison.",
   size=13, color=SLATE)

notes(s, (
    "Ontology is objective; epistemology is positivist. The approach is quantitative-first, with constructs "
    "informed by an interpretivist reading of the literature. The design is a cross-sectional survey. "
    "An explanatory sequential qualitative phase is acknowledged if SEM later needs unpacking, but it is "
    "not the primary design. The problem is comparative: interviews with twenty-two urban Malaysians "
    "cannot measure latent constructs across eight Sri Lankan sites. Augmented TPB studies in Zimbabwe, "
    "India and Turkey show that one quantitative model can test several theories together. That is the "
    "alignment between questions, contribution, and method."
))


# -----------------------------------------------------------------------------
# SLIDE 6 — Setting, population, sample
# -----------------------------------------------------------------------------
s = prs.slides.add_slide(blank)
bg(s)
header_bar(s, "Research methodology  /  setting, population & sample",
           "Eight sites, 1,000 decision-makers, power for urban–rural comparison")
footer(s, 6)

# setting
tb(s, Inches(0.45), Inches(1.12), Inches(12.4), Inches(0.28),
   "RESEARCH SETTING  ·  UNIT OF ANALYSIS  ·  TARGET POPULATION", size=11, bold=True, color=GOLD)

box(s, Inches(0.4), Inches(1.42), Inches(12.5), Inches(1.55), WHITE, LINE, 0.75)
tb(s, Inches(0.6), Inches(1.52), Inches(12.1), Inches(1.3),
   "Setting: seven rural districts selected as the most informative rural contrast — Hambantota, Ampara, Monaragala, "
   "Trincomalee, Kurunegala, Matale and Nuwara Eliya — with Colombo as the urban comparator and the country’s most "
   "organic-saturated market.\n"
   "Unit of analysis: the household.  Target population / participants: food-purchase decision-makers, aged 18 and above. "
   "Eligibility is confirmed by a screening item: who decides what food to buy for the household.",
   size=13, color=SLATE)

# district chips
rural = ["Hambantota", "Ampara", "Monaragala", "Trincomalee", "Kurunegala", "Matale", "Nuwara Eliya"]
for i, d in enumerate(rural):
    sh = box(s, Inches(0.4) + Inches(i * 1.52), Inches(3.08), Inches(1.44), Inches(0.42), MINT, SAGE, 0.8)
    shape_text(sh, d, 10, True, FOREST)
sh = box(s, Inches(11.05), Inches(3.08), Inches(1.85), Inches(0.42), DEEP)
shape_text(sh, "Colombo  ·  urban", 11, True, WHITE)

# sample three cards
cards = [
    (Inches(0.4), DEEP, "Target sample",
     "n = 1,000\n100 × 7 rural districts  =  700\n300 from Colombo (tripled urban allocation)"),
    (Inches(4.6), TEAL, "Statistical justification",
     "Cochran (1977): n₀ ≈ 384 at 95% CI, e = 0.05, p = 0.5.\n"
     "Design effect 1.5–2.0 for multi-stage clusters → ~580–770.\n"
     "Target 1,000 still exceeds this, and supports district and rural–urban strata with independent power."),
    (Inches(8.8), TERR, "Why 300 in Colombo?",
     "Malkanthi & Sivashankar (2021): ~19% active organic purchasers.\n"
     "At n = 100 → ≈19 cases (too thin for OC subgroup).\n"
     "At n = 300 → ≈57 cases — enough to test the affluence assumption and the intention–behaviour gap in the most saturated market."),
]
for x, accent, title, body in cards:
    box(s, x, Inches(3.62), Inches(4.05), Inches(2.4), WHITE, LINE, 0.75)
    rect(s, x, Inches(3.62), Inches(4.05), Inches(0.08), accent)
    tb(s, x + Inches(0.2), Inches(3.78), Inches(3.65), Inches(0.35), title, size=14, bold=True, color=FOREST)
    tb(s, x + Inches(0.2), Inches(4.18), Inches(3.65), Inches(1.7), body, size=12, color=SLATE)

# precedent
tb(s, Inches(0.45), Inches(6.12), Inches(12.4), Inches(0.90),
   "Precedent: Malkanthi & Sivashankar (2021) used 100 participants per city in a six-city urban study — the per-district rural quota follows that practice. "
   "Bolarinwa (2020) supports the Cochran baseline before the design-effect uplift. The SEM analysis is powered to compare districts and rural vs urban independently.",
   size=13, color=SLATE)

notes(s, (
    "Seven rural districts — Hambantota, Ampara, Monaragala, Trincomalee, Kurunegala, Matale and "
    "Nuwara Eliya — sit against Colombo. The unit of analysis is the household; participants are "
    "food-purchase decision-makers aged eighteen and over. Target n is one thousand: one hundred per "
    "rural district and three hundred in Colombo. Cochran gives about 384; a cluster design effect of "
    "1.5 to 2.0 lifts that to 580–770. One thousand still exceeds that. Colombo is tripled because "
    "prior work found only a 19 percent incidence of active organic purchasers. One hundred cases "
    "would yield about nineteen active buyers; three hundred yields about fifty-seven — enough to "
    "test affluence and the intention–behaviour gap in the most saturated market."
))


# -----------------------------------------------------------------------------
# SLIDE 7 — Sampling & data collection
# -----------------------------------------------------------------------------
s = prs.slides.add_slide(blank)
bg(s)
header_bar(s, "Research methodology  /  sampling, instruments & fieldwork",
           "Purposive sites, probability households, trilingual questionnaire")
footer(s, 7)

# two columns
box(s, Inches(0.4), Inches(1.15), Inches(6.35), Inches(5.88), WHITE, LINE, 0.75)
rect(s, Inches(0.4), Inches(1.15), Inches(6.35), Inches(0.46), FOREST)
tb(s, Inches(0.6), Inches(1.18), Inches(6.0), Inches(0.4),
   "Sampling strategy", size=15, bold=True, color=WHITE, anchor=MSO_ANCHOR.MIDDLE)

tb(s, Inches(0.6), Inches(1.72), Inches(5.95), Inches(0.7),
   "Districts are purposive (Memon et al., 2025): chosen on inclusion–exclusion criteria that make them empirically most informative for the hypothesis. "
   "Within districts, households are drawn by multi-stage probability sampling to limit selection bias in a dispersed population (Wijesinghe & Nazreen, 2020).",
   size=12, color=SLATE)

stages = [
    ("1", "Districts", "8 sites purposively selected\n(7 rural + Colombo)"),
    ("2", "GN divisions", "5 GN / rural district;  15 GN in Colombo\n(random; geographic spread)"),
    ("3", "Villages", "2 villages per GN  →  10 / rural district (70)\nand 30 in Colombo"),
    ("4", "Households", "10 households per village  →  700 rural\n+ 300 Colombo  =  1,000"),
]
for i, (num, title, body) in enumerate(stages):
    y = Inches(2.50) + Inches(i * 1.05)
    nbox = box(s, Inches(0.65), y, Inches(0.48), Inches(0.48), DEEP)
    shape_text(nbox, num, 16, True, WHITE)
    tb(s, Inches(1.28), y - Inches(0.02), Inches(5.2), Inches(0.32), title, size=14, bold=True, color=FOREST)
    tb(s, Inches(1.28), y + Inches(0.30), Inches(5.2), Inches(0.62), body, size=12, color=SLATE)

# GN counts footnote
tb(s, Inches(0.6), Inches(6.58), Inches(5.95), Inches(0.32),
   "GN sampling frame (DCS, 2021): 230–1,610 divisions per district",
   size=10, color=MUTED)

# right: instruments
box(s, Inches(6.95), Inches(1.15), Inches(5.95), Inches(5.88), WHITE, LINE, 0.75)
rect(s, Inches(6.95), Inches(1.15), Inches(5.95), Inches(0.46), NAVY)
tb(s, Inches(7.15), Inches(1.18), Inches(5.55), Inches(0.4),
   "Instrument, fieldwork & quality", size=15, bold=True, color=WHITE, anchor=MSO_ANCHOR.MIDDLE)

inst = [
    ("Instrument",
     "Structured, self-administered questionnaire. Drafted in English; translated into Sinhala and Tamil by a sworn translator."),
    ("Mode & staff",
     "Completed independently by the respondent. One enumerator per district, briefed on objectives, sampling and ethics to reduce interviewer bias (Bowling, 2005)."),
    ("Access & legitimacy",
     "GN officer contacted for the household listing (DCS, 2021); may accompany the first visit to establish trust (Mikkelsen, 2005). Daytime visits only, 09:00–16:00. Screening item before the main questionnaire."),
    ("Quality control",
     "Supervisory oversight for procedural deviation and fabrication. Principal investigator conducts random field visits and spot checks across districts."),
    ("Pilot",
     "≈40 respondents: 10 from each of three agro-climatic zones (n = 30) plus 10 from Colombo — feasibility and translation fidelity."),
    ("If mixed methods later",
     "Explanatory sequential interviews will be designed only if the quantitative results require qualitative follow-up."),
]
y = Inches(1.72)
for title, body in inst:
    tb(s, Inches(7.15), y, Inches(5.55), Inches(0.26), title, size=12, bold=True, color=TEAL)
    tb(s, Inches(7.15), y + Inches(0.24), Inches(5.55), Inches(0.58), body, size=11, color=SLATE)
    y += Inches(0.85)

notes(s, (
    "Districts are purposive so they are informative for the hypothesis. Inside districts, sampling is "
    "probability-based and multi-stage: five GN divisions per rural district and fifteen in Colombo; "
    "two villages per GN; ten households per village — seven hundred rural, three hundred Colombo. "
    "The questionnaire is structured, self-administered, and translated into Sinhala and Tamil. One "
    "enumerator per district is briefed to cut interviewer bias. We obtain the household list from the "
    "GN officer, visit in daytime only, and screen for the food-purchase decision-maker. I will "
    "spot-check the field. A forty-person pilot covers three agro-climatic zones and Colombo."
))


# -----------------------------------------------------------------------------
# SLIDE 8 — Analysis, ethics, limitations, alignment
# -----------------------------------------------------------------------------
s = prs.slides.add_slide(blank)
bg(s)
header_bar(s, "Research methodology  /  analysis, ethics, limitations",
           "Two-stage analysis in SPSS and AMOS — and the bounds of the claim")
footer(s, 8)

# stage 1 and 2
box(s, Inches(0.4), Inches(1.15), Inches(6.35), Inches(3.35), WHITE, LINE, 0.75)
rect(s, Inches(0.4), Inches(1.15), Inches(6.35), Inches(0.44), TEAL)
tb(s, Inches(0.6), Inches(1.18), Inches(6.0), Inches(0.38),
   "Stage 1  ·  IBM SPSS", size=15, bold=True, color=WHITE, anchor=MSO_ANCHOR.MIDDLE)
tb(s, Inches(0.6), Inches(1.70), Inches(5.95), Inches(2.6),
   "• Data screening: missing values, outliers, normality\n"
   "• Descriptive statistics of comparative consumption frequencies\n"
   "• Reliability of all multi-item scales\n"
   "• One-way ANOVA with post-hoc tests across all eight sites\n"
   "• Independent-samples t-tests on collapsed rural (7 districts) versus urban (Colombo) as a preliminary contrast\n\n"
   "Purpose: establish measurement quality and mean differences before the structural test.",
   size=13, color=SLATE)

box(s, Inches(6.95), Inches(1.15), Inches(5.95), Inches(3.35), WHITE, LINE, 0.75)
rect(s, Inches(6.95), Inches(1.15), Inches(5.95), Inches(0.44), NAVY)
tb(s, Inches(7.15), Inches(1.18), Inches(5.55), Inches(0.38),
   "Stage 2  ·  IBM SPSS AMOS  (SEM)", size=15, bold=True, color=WHITE, anchor=MSO_ANCHOR.MIDDLE)
tb(s, Inches(7.15), Inches(1.70), Inches(5.55), Inches(2.6),
   "• Structural test of the augmented TPB model and hypotheses\n"
   "• Moderating role of perceptual barriers on intention → OC (Kline, 2016)\n"
   "• Multi-group comparison across four aggregated groups: agro-climatic zones + Colombo — not eight districts — to keep per-group n adequate (Kline, 2016)\n"
   "• Invariance testing of the same latent structure across urban and rural groups (Hair et al., 2019)\n"
   "• Latent constructs: values, attitude, SN, PBC, intention, behaviour, barriers",
   size=13, color=SLATE)

# ethics + limitations
box(s, Inches(0.4), Inches(4.62), Inches(6.35), Inches(2.42), WHITE, LINE, 0.75)
rect(s, Inches(0.4), Inches(4.62), Inches(0.10), Inches(2.42), DEEP)
tb(s, Inches(0.7), Inches(4.72), Inches(5.85), Inches(0.32), "Ethical considerations", size=14, bold=True, color=FOREST)
tb(s, Inches(0.7), Inches(5.08), Inches(5.85), Inches(1.8),
   "Non-interventional human-subjects survey. Approval will be sought from the University of Colombo Faculty of Graduate Studies Ethics Review Committee, consistent with Sri Lankan requirements.\n\n"
   "Principles: informed consent, no harm, no deception, confidentiality. Participant Information Sheet and written consent (signature or thumbprint) in English, Sinhala and Tamil. Right to withdraw. No names or identifiers collected; responses anonymised at every stage.",
   size=12, color=SLATE)

box(s, Inches(6.95), Inches(4.62), Inches(5.95), Inches(2.42), WHITE, LINE, 0.75)
rect(s, Inches(6.95), Inches(4.62), Inches(0.10), Inches(2.42), TERR)
tb(s, Inches(7.25), Inches(4.72), Inches(5.45), Inches(0.32), "Limitations (claimed modestly)", size=14, bold=True, color=FOREST)
tb(s, Inches(7.25), Inches(5.08), Inches(5.45), Inches(1.8),
   "Self-report: social desirability and recall of frequency/spend. Purposive districts: not a nationally representative spatial sample; limited ecological coverage. Cross-section: associations, not change over time — a longitudinal design would better trace rural OC drivers. Extant Sri Lankan OC evidence is mostly urban, which this design begins to correct but cannot fully erase as a literature constraint.",
   size=12, color=SLATE)

notes(s, (
    "Analysis has two stages. SPSS: screening, descriptives, reliability, eight-site ANOVA, and a "
    "rural-versus-urban t-test. AMOS then tests the structural model, the barrier moderators, and "
    "compares four groups — agro-climatic zones plus Colombo — so each group keeps enough cases for "
    "stable SEM. Invariance testing is how urban and rural paths are compared. Ethics: Faculty of "
    "Graduate Studies review, trilingual consent, no names, anonymised data. Limitations: self-report, "
    "purposive geography, cross-section, and an urban-heavy local literature. Framework and method "
    "are aligned: income, values, reasoned action and barriers, tested with a sample and an estimator "
    "built for urban–rural comparison."
))


out = "/workspace/presentation/Organic_Consumption_Framework_and_Methodology.pptx"
prs.save(out)
print("Wrote", out)
print("Slides:", len(prs.slides))
