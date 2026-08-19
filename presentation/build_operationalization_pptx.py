#!/usr/bin/env python3
"""Part III — Operationalisation of Constructs.

One table of independent variables: theoretical definition, operational
indicators, sample item, measurement scale, and theoretical source.
"""

from lxml import etree
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Inches, Pt

# Palette — readable academic table, restrained colour from the source outline
NAVY = RGBColor(0x1B, 0x36, 0x5D)
NAVY_2 = RGBColor(0x24, 0x4A, 0x7A)
INK = RGBColor(0x1F, 0x29, 0x37)
GREY = RGBColor(0x4B, 0x55, 0x63)
MID = RGBColor(0x6B, 0x72, 0x80)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
PALE = RGBColor(0xF4, 0xF6, 0xF8)
ROW_A = RGBColor(0xEE, 0xF4, 0xF1)  # EKC
ROW_B = RGBColor(0xFD, 0xF6, 0xEE)  # Schwartz
ROW_C = RGBColor(0xF8, 0xF1, 0xE7)
LINE = RGBColor(0xD1, 0xD5, 0xDB)
TEAL = RGBColor(0x2D, 0x6A, 0x4F)
ORANGE = RGBColor(0xB8, 0x5C, 0x38)
GOLD = RGBColor(0xC2, 0x41, 0x0C)

W, H = Inches(13.333), Inches(7.5)
FONT = "Calibri"

HEADERS = [
    "Independent variable",
    "Theoretical definition",
    "Operational indicators",
    "Sample item",
    "Measurement scale",
    "Source(s)",
]

# Column widths sum to 12.53 in (0.40 in margins each side)
COL_W = [
    Inches(1.55),
    Inches(2.70),
    Inches(2.25),
    Inches(2.70),
    Inches(1.78),
    Inches(1.55),
]

ROWS = [
    {
        "group": "EKC",
        "name": "Income (EKC)",
        "group_label": "Environmental Kuznets Curve",
        "definition": (
            "Household economic capacity. Under the Environmental Kuznets Curve, "
            "after a turning point higher income is linked to greater environmental "
            "concern and to greener consumption, including organic food."
        ),
        "indicators": (
            "• Monthly household income (LKR)\n"
            "• Income band / quintile\n"
            "• Capacity to afford organic food"
        ),
        "item": (
            "What is your household’s approximate total monthly income "
            "(Sri Lankan Rupees)?"
        ),
        "scale": (
            "Ordinal LKR bands (e.g. below 25,000; 25,000–49,999; "
            "50,000–99,999; 100,000–149,999; 150,000 and above)."
        ),
        "source": "Grossman & Krueger (1991, 1995); Dinda (2004); Stern (2004)",
        "fill": ROW_A,
        "accent": TEAL,
    },
    {
        "group": "Schwartz",
        "name": "Security",
        "group_label": "Schwartz — Conservation",
        "definition": (
            "A conservation value: safety, harmony and stability of society, of "
            "relationships, and of the self. Here it captures food-safety and "
            "risk-reduction motives for buying organic food."
        ),
        "indicators": (
            "• Preference for secure surroundings\n"
            "• Concern for family health and food safety\n"
            "• Desire for social order and risk reduction"
        ),
        "item": (
            "It is important to me to live in secure surroundings. I avoid "
            "anything that might endanger my family’s safety."
        ),
        "scale": (
            "6-point PVQ similarity scale: 1 = Not like me at all … 6 = Very "
            "much like me. Multi-item mean score."
        ),
        "source": "Schwartz (1992); Schwartz et al. (2012); ESS PVQ-21",
        "fill": ROW_B,
        "accent": ORANGE,
    },
    {
        "group": "Schwartz",
        "name": "Tradition",
        "group_label": "Schwartz — Conservation",
        "definition": (
            "A conservation value: respect, commitment and acceptance of the "
            "customs and ideas that one’s culture or religion provides. Organic "
            "buying may be read as either customary foodways or a break from them."
        ),
        "indicators": (
            "• Respect for family and religious customs\n"
            "• Preference for customary foodways\n"
            "• Reluctance to go against tradition"
        ),
        "item": (
            "Tradition is important to me. I try to follow the customs handed "
            "down by my religion or my family."
        ),
        "scale": (
            "6-point PVQ similarity scale: 1 = Not like me at all … 6 = Very "
            "much like me. Multi-item mean score."
        ),
        "source": "Schwartz (1992); Schwartz et al. (2012); ESS PVQ-21",
        "fill": ROW_C,
        "accent": ORANGE,
    },
    {
        "group": "Schwartz",
        "name": "Benevolence",
        "group_label": "Schwartz — Self-transcendence",
        "definition": (
            "A self-transcendence value: preserving and enhancing the welfare of "
            "people with whom one is in frequent personal contact (the in-group). "
            "Expected to support a pro-social, care-based attitude toward organic food."
        ),
        "indicators": (
            "• Helping people around oneself\n"
            "• Loyalty to family and close others\n"
            "• Care for household and community well-being"
        ),
        "item": (
            "It is very important to me to help the people around me. I want to "
            "care for their well-being."
        ),
        "scale": (
            "6-point PVQ similarity scale: 1 = Not like me at all … 6 = Very "
            "much like me. Multi-item mean score."
        ),
        "source": "Schwartz (1992); Schwartz et al. (2012); ESS PVQ-21",
        "fill": ROW_B,
        "accent": ORANGE,
    },
    {
        "group": "Schwartz",
        "name": "Power / prestige",
        "group_label": "Schwartz — Self-enhancement",
        "definition": (
            "A self-enhancement value: social status, prestige, and control or "
            "dominance over people and resources. May drive status-based organic "
            "consumption more in urban than in rural markets."
        ),
        "indicators": (
            "• Desire for respect and social standing\n"
            "• Concern with image and admiration\n"
            "• Using consumption to signal status"
        ),
        "item": (
            "It is important to me to get respect from others. I want people to "
            "do what I say and to admire what I achieve."
        ),
        "scale": (
            "6-point PVQ similarity scale: 1 = Not like me at all … 6 = Very "
            "much like me. Multi-item mean score."
        ),
        "source": "Schwartz (1992); Schwartz et al. (2012); ESS PVQ-21",
        "fill": ROW_C,
        "accent": GOLD,
    },
]


def set_run(run, size, bold=False, color=INK, italic=False):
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


def tb(slide, l, t, w, h, text, size=20, bold=False, color=INK,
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


def notes(slide, text):
    slide.notes_slide.notes_text_frame.text = text


def set_cell_margins(cell, l=50000, r=50000, t=40000, b=40000):
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    mar = {
        "marL": str(l),
        "marR": str(r),
        "marT": str(t),
        "marB": str(b),
    }
    for attr, val in mar.items():
        tcPr.set(attr, val)


def set_cell_fill(cell, rgb):
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    # remove existing solid fill
    for child in list(tcPr):
        if child.tag == qn("a:solidFill"):
            tcPr.remove(child)
    solid = etree.SubElement(tcPr, qn("a:solidFill"))
    srgb = etree.SubElement(solid, qn("a:srgbClr"))
    srgb.set("val", f"{rgb[0]:02X}{rgb[1]:02X}{rgb[2]:02X}")


def set_cell_border(cell, color=LINE, width_pt=0.75):
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    ln_w = str(int(width_pt * 12700))
    hex_c = f"{color[0]:02X}{color[1]:02X}{color[2]:02X}"
    for edge in ("lnL", "lnR", "lnT", "lnB"):
        for old in tcPr.findall(qn(f"a:{edge}")):
            tcPr.remove(old)
        ln = etree.SubElement(tcPr, qn(f"a:{edge}"))
        ln.set("w", ln_w)
        ln.set("cap", "flat")
        ln.set("cmpd", "sng")
        ln.set("algn", "ctr")
        sf = etree.SubElement(ln, qn("a:solidFill"))
        srgb = etree.SubElement(sf, qn("a:srgbClr"))
        srgb.set("val", hex_c)
        etree.SubElement(ln, qn("a:prstDash")).set("val", "solid")


def write_cell(cell, text, size=10, bold=False, color=INK, align=PP_ALIGN.LEFT,
               anchor=MSO_ANCHOR.TOP, italic=False, fill=None, second_line=None,
               second_size=8, second_color=MID):
    if fill is not None:
        set_cell_fill(cell, fill)
    set_cell_margins(cell)
    set_cell_border(cell)
    tf = cell.text_frame
    tf.word_wrap = True
    try:
        tf._txBody.bodyPr.set(
            "anchor",
            {MSO_ANCHOR.TOP: "t", MSO_ANCHOR.MIDDLE: "ctr", MSO_ANCHOR.BOTTOM: "b"}[anchor],
        )
    except Exception:
        pass

    # First paragraph
    p = tf.paragraphs[0]
    p.alignment = align
    p.space_before = Pt(0)
    p.space_after = Pt(0)
    p.line_spacing = 1.08
    # clear existing runs
    p.clear()
    run = p.add_run()
    run.text = text
    set_run(run, size, bold, color, italic)

    if second_line:
        p2 = tf.add_paragraph()
        p2.alignment = align
        p2.space_before = Pt(2)
        p2.space_after = Pt(0)
        p2.line_spacing = 1.05
        run2 = p2.add_run()
        run2.text = second_line
        set_run(run2, second_size, False, second_color, True)


def add_table(slide, rows_data):
    n_rows = 1 + len(rows_data)
    n_cols = len(HEADERS)
    left = Inches(0.40)
    top = Inches(1.18)
    width = sum(COL_W, Inches(0))
    height = Inches(5.85)
    table_shape = slide.shapes.add_table(n_rows, n_cols, left, top, width, height)
    table = table_shape.table

    for i, w in enumerate(COL_W):
        table.columns[i].width = w

    # Header height
    table.rows[0].height = Inches(0.42)
    body_h = int((height - Inches(0.42)) / len(rows_data))
    for r in range(1, n_rows):
        table.rows[r].height = body_h

    for c, header in enumerate(HEADERS):
        cell = table.cell(0, c)
        write_cell(
            cell, header, size=11, bold=True, color=WHITE,
            align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, fill=NAVY,
        )

    keys = ["name", "definition", "indicators", "item", "scale", "source"]
    for r, row in enumerate(rows_data, start=1):
        for c, key in enumerate(keys):
            cell = table.cell(r, c)
            if c == 0:
                write_cell(
                    cell,
                    row["name"],
                    size=12,
                    bold=True,
                    color=row["accent"],
                    align=PP_ALIGN.LEFT,
                    anchor=MSO_ANCHOR.MIDDLE,
                    fill=row["fill"],
                    second_line=row["group_label"],
                    second_size=9,
                    second_color=GREY,
                )
            else:
                write_cell(
                    cell,
                    row[key],
                    size=10,
                    bold=False,
                    color=INK,
                    align=PP_ALIGN.LEFT,
                    anchor=MSO_ANCHOR.TOP,
                    fill=row["fill"],
                )
    return table


def main():
    prs = Presentation()
    prs.slide_width = W
    prs.slide_height = H
    blank = prs.slide_layouts[6]

    # -------------------------------------------------------------------------
    # 1. Title
    # -------------------------------------------------------------------------
    s = prs.slides.add_slide(blank)
    bar = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), W, Inches(0.12))
    bar.fill.solid()
    bar.fill.fore_color.rgb = NAVY
    bar.line.fill.background()

    tb(s, Inches(0.7), Inches(2.15), Inches(12.0), Inches(0.45),
       "Part III", size=16, bold=True, color=TEAL)
    tb(s, Inches(0.7), Inches(2.55), Inches(12.0), Inches(1.1),
       "Operationalisation of Constructs",
       size=36, bold=True, color=NAVY, anchor=MSO_ANCHOR.MIDDLE)
    tb(s, Inches(0.7), Inches(3.75), Inches(12.0), Inches(0.9),
       "Independent variables: Environmental Kuznets Curve and Schwartz’s Value Theory",
       size=18, color=GREY)
    tb(s, Inches(0.7), Inches(5.55), Inches(12.0), Inches(0.55),
       "Organic food buying in urban and rural Sri Lanka  ·  University of Colombo",
       size=14, color=MID)
    notes(s, (
        "This section shows how each independent variable is turned into something "
        "we can measure. One table covers income from the Environmental Kuznets Curve "
        "and four values from Schwartz: security, tradition, benevolence, and power or prestige. "
        "For each variable the table gives the theoretical definition, the operational "
        "indicators, a sample questionnaire item, the measurement scale, and the source."
    ))

    # -------------------------------------------------------------------------
    # 2. The single table
    # -------------------------------------------------------------------------
    s = prs.slides.add_slide(blank)
    tb(s, Inches(0.40), Inches(0.22), Inches(11.4), Inches(0.42),
       "Independent variables — operationalisation",
       size=22, bold=True, color=NAVY, anchor=MSO_ANCHOR.MIDDLE)
    tb(s, Inches(0.40), Inches(0.64), Inches(12.5), Inches(0.46),
       "Each construct is operationalised with a theoretical definition, operational "
       "indicators, a sample questionnaire item, the measurement scale, and its theoretical source.",
       size=12, color=GREY)

    add_table(s, ROWS)

    notes(s, (
        "Walk the table by column, not by row. First, theoretical definition: what the "
        "construct means in the theory. Income is household economic capacity under the "
        "Environmental Kuznets Curve — after a turning point, higher income should mean "
        "more environmental concern and more organic buying. Security is safety and "
        "stability, including food-safety motives. Tradition is respect for custom, which "
        "may either support or suppress organic buying. Benevolence is care for close others. "
        "Power or prestige is status and control, and may matter more in Colombo. "
        "Second, operational indicators: the observable signs we collect. Third, a sample "
        "item: income is an ordinal LKR band; the four values use first-person adaptations "
        "of the Portrait Values Questionnaire. Fourth, measurement scale: income bands versus "
        "the six-point PVQ similarity scale, averaged across items. Fifth, sources: "
        "Grossman and Krueger, Dinda, and Stern for income; Schwartz 1992 and 2012, and the "
        "ESS PVQ-21, for the values. Power or prestige is included because it is an "
        "independent variable in the conceptual framework, even though some outlines list "
        "only security, tradition, and benevolence under Schwartz."
    ))

    out = "/workspace/presentation/Part_III_Operationalisation_of_Constructs.pptx"
    prs.save(out)
    print("Wrote", out, "slides", len(prs.slides), "rows", len(ROWS))


if __name__ == "__main__":
    main()
