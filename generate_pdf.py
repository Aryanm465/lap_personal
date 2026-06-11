from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm, mm
from reportlab.lib import colors
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table,
                                 TableStyle, PageBreak, HRFlowable, KeepTogether)
from reportlab.graphics.shapes import Drawing, Rect, String, Line, Polygon
from reportlab.graphics import renderPDF
from reportlab.platypus.flowables import Flowable
import os

# ── Color Palette ──────────────────────────────────────────────────────────────
NAVY        = colors.HexColor('#1B2A4A')
ORANGE      = colors.HexColor('#E8620A')
CRITICAL    = colors.HexColor('#C62828')
CRITICAL_BG = colors.HexColor('#FFEBEE')
HIGH        = colors.HexColor('#E65100')
HIGH_BG     = colors.HexColor('#FFF3E0')
MEDIUM      = colors.HexColor('#F57F17')
MEDIUM_BG   = colors.HexColor('#FFFDE7')
LIGHT_BG    = colors.HexColor('#F5F7FA')
DIVIDER     = colors.HexColor('#E0E4EA')
WHITE       = colors.white
TEXT_DARK   = colors.HexColor('#1A1A2E')
TEXT_GREY   = colors.HexColor('#5A6272')
ACCENT_BLUE = colors.HexColor('#1565C0')
AI_BG       = colors.HexColor('#E8F5E9')
AI_COLOR    = colors.HexColor('#2E7D32')

PAGE_W, PAGE_H = A4
MARGIN = 2 * cm
CONTENT_W = PAGE_W - 2 * MARGIN   # 481.89 pts
INNER_W   = CONTENT_W - 28        # inside a box with 14pt l+r padding → 453.89 pts

# ── Document Setup ─────────────────────────────────────────────────────────────
OUTPUT_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'lap_tat_analysis.pdf')

def build_doc():
    doc = SimpleDocTemplate(
        OUTPUT_PATH,
        pagesize=A4,
        rightMargin=MARGIN, leftMargin=MARGIN,
        topMargin=MARGIN, bottomMargin=MARGIN,
        title="LAP TAT Reduction — Field Observations & Problem Analysis"
    )

    styles = get_styles()
    story  = []

    story += cover_page(styles)
    story += executive_summary(styles)
    story += field_observations(styles)
    story += problem_inventory(styles)
    story += ai_interventions(styles)
    story += recommendation(styles)

    doc.build(story, onFirstPage=add_footer, onLaterPages=add_footer)
    print(f"PDF generated: {OUTPUT_PATH}")

# ── Footer ─────────────────────────────────────────────────────────────────────
def add_footer(canvas, doc):
    canvas.saveState()
    canvas.setFont('Helvetica', 8)
    canvas.setFillColor(TEXT_GREY)
    canvas.drawString(MARGIN, 1.2 * cm, "InCred Financial Services — LAP Product | Confidential")
    canvas.drawRightString(PAGE_W - MARGIN, 1.2 * cm, f"Page {doc.page}")
    canvas.setStrokeColor(DIVIDER)
    canvas.setLineWidth(0.5)
    canvas.line(MARGIN, 1.5 * cm, PAGE_W - MARGIN, 1.5 * cm)
    canvas.restoreState()

# ── Styles ─────────────────────────────────────────────────────────────────────
def get_styles():
    base = getSampleStyleSheet()
    s = {}

    s['cover_title'] = ParagraphStyle('cover_title', fontName='Helvetica-Bold',
        fontSize=28, textColor=WHITE, leading=36, spaceAfter=8)
    s['cover_sub'] = ParagraphStyle('cover_sub', fontName='Helvetica',
        fontSize=13, textColor=colors.HexColor('#BDD0F0'), leading=18, spaceAfter=6)
    s['cover_meta'] = ParagraphStyle('cover_meta', fontName='Helvetica',
        fontSize=10, textColor=colors.HexColor('#90A8D0'), leading=16)

    s['section_title'] = ParagraphStyle('section_title', fontName='Helvetica-Bold',
        fontSize=16, textColor=NAVY, leading=22, spaceBefore=18, spaceAfter=10)
    s['section_sub'] = ParagraphStyle('section_sub', fontName='Helvetica-Bold',
        fontSize=12, textColor=NAVY, leading=16, spaceBefore=12, spaceAfter=6)

    s['body'] = ParagraphStyle('body', fontName='Helvetica',
        fontSize=9.5, textColor=TEXT_DARK, leading=15, spaceAfter=6)
    s['body_grey'] = ParagraphStyle('body_grey', fontName='Helvetica',
        fontSize=9, textColor=TEXT_GREY, leading=14, spaceAfter=4)
    s['bullet'] = ParagraphStyle('bullet', fontName='Helvetica',
        fontSize=9.5, textColor=TEXT_DARK, leading=14, leftIndent=14,
        bulletIndent=4, spaceAfter=3)

    s['label'] = ParagraphStyle('label', fontName='Helvetica-Bold',
        fontSize=8.5, textColor=TEXT_GREY, leading=12, spaceAfter=2,
        spaceBefore=6)
    s['value'] = ParagraphStyle('value', fontName='Helvetica',
        fontSize=9.5, textColor=TEXT_DARK, leading=14, spaceAfter=4)

    s['callout'] = ParagraphStyle('callout', fontName='Helvetica-BoldOblique',
        fontSize=9.5, textColor=NAVY, leading=14)

    s['tag_critical'] = ParagraphStyle('tag_critical', fontName='Helvetica-Bold',
        fontSize=8, textColor=CRITICAL, leading=10)
    s['tag_high'] = ParagraphStyle('tag_high', fontName='Helvetica-Bold',
        fontSize=8, textColor=HIGH, leading=10)
    s['tag_medium'] = ParagraphStyle('tag_medium', fontName='Helvetica-Bold',
        fontSize=8, textColor=MEDIUM, leading=10)

    s['ai_title'] = ParagraphStyle('ai_title', fontName='Helvetica-Bold',
        fontSize=10.5, textColor=AI_COLOR, leading=14, spaceAfter=4)
    s['rec_title'] = ParagraphStyle('rec_title', fontName='Helvetica-Bold',
        fontSize=11, textColor=NAVY, leading=15, spaceAfter=4)

    s['number_label'] = ParagraphStyle('number_label', fontName='Helvetica-Bold',
        fontSize=22, textColor=ORANGE, leading=26)

    s['obs_title'] = ParagraphStyle('obs_title', fontName='Helvetica-Bold',
        fontSize=11, textColor=NAVY, leading=15, spaceAfter=4)

    return s

# ── Helpers ────────────────────────────────────────────────────────────────────
def section_header(title, styles, subtitle=None):
    elems = []
    elems.append(HRFlowable(width='100%', thickness=2.5, color=NAVY, spaceAfter=8))
    elems.append(Paragraph(title, styles['section_title']))
    if subtitle:
        elems.append(Paragraph(subtitle, styles['body_grey']))
    return elems

def colored_box(content_rows, bg, border_color, styles, left_accent=None, width=None):
    """Render a colored callout box as a 1-cell table."""
    if width is None:
        width = CONTENT_W
    inner = []
    for row in content_rows:
        inner.append(Paragraph(row[0], styles[row[1]]))
    tbl = Table([[inner]], colWidths=[width])
    style = [
        ('BACKGROUND', (0,0), (-1,-1), bg),
        ('BOX', (0,0), (-1,-1), 0.8, border_color),
        ('TOPPADDING', (0,0), (-1,-1), 10),
        ('BOTTOMPADDING', (0,0), (-1,-1), 10),
        ('LEFTPADDING', (0,0), (-1,-1), 14),
        ('RIGHTPADDING', (0,0), (-1,-1), 14),
        ('ROWBACKGROUNDS', (0,0), (-1,-1), [bg]),
    ]
    if left_accent:
        style.append(('LINEBEFORE', (0,0), (0,-1), 4, left_accent))
    tbl.setStyle(TableStyle(style))
    return tbl

def p(text, style):
    return Paragraph(text, style)

def sp(h=0.3):
    return Spacer(1, h * cm)

def hr(color=DIVIDER):
    return HRFlowable(width='100%', thickness=0.5, color=color, spaceAfter=6, spaceBefore=6)

# ── TAT Bar Chart ──────────────────────────────────────────────────────────────
def tat_chart():
    drawing = Drawing(PAGE_W - 2*MARGIN, 200)
    chart_x, chart_y = 160, 20
    chart_w = PAGE_W - 2*MARGIN - chart_x - 20
    chart_h = 165

    segments = [
        ("Pre-LOS + BM Queue",        1,  3,  ACCENT_BLUE),
        ("Login Acceptance (Stage 1)", 1,  2,  colors.HexColor('#5C6BC0')),
        ("Credit Underwriting + Vendor Tracks", 7, 15, colors.HexColor('#FF8F00')),
        ("Query Loops (2–3 cycles)",   10, 20, CRITICAL),
        ("Rate / Insurance / Checker", 3,  7,  colors.HexColor('#FFA726')),
        ("Doc Upload + Checking (8–11)",5, 10, colors.HexColor('#66BB6A')),
    ]

    row_h = chart_h / len(segments)
    max_val = 20

    for i, (label, lo, hi, color) in enumerate(segments):
        y = chart_y + (len(segments) - 1 - i) * row_h

        # bar background track
        drawing.add(Rect(chart_x, y + 4, chart_w, row_h - 8,
                         fillColor=colors.HexColor('#F0F0F0'), strokeColor=None))

        # actual bar (use midpoint)
        mid = (lo + hi) / 2
        bar_w = (mid / max_val) * chart_w
        drawing.add(Rect(chart_x, y + 4, bar_w, row_h - 8,
                         fillColor=color, strokeColor=None))

        # range label
        drawing.add(String(chart_x + bar_w + 6, y + row_h/2 - 3,
                           f"{lo}–{hi}d",
                           fontName='Helvetica-Bold', fontSize=8,
                           fillColor=TEXT_DARK))

        # row label
        drawing.add(String(0, y + row_h/2 - 4, label,
                           fontName='Helvetica', fontSize=8.2,
                           fillColor=TEXT_DARK))

    # x-axis tick labels
    for v in [0, 5, 10, 15, 20]:
        x = chart_x + (v / max_val) * chart_w
        drawing.add(Line(x, chart_y - 4, x, chart_y + chart_h,
                         strokeColor=DIVIDER, strokeWidth=0.5))
        drawing.add(String(x - 6, chart_y - 14, f"{v}d",
                           fontName='Helvetica', fontSize=7.5, fillColor=TEXT_GREY))

    # Highlight annotation for query loops
    q_idx = 3
    qy = chart_y + (len(segments) - 1 - q_idx) * row_h
    drawing.add(String(chart_x + 2, qy + row_h/2 - 3, "← Largest controllable lever",
                       fontName='Helvetica-BoldOblique', fontSize=7.5,
                       fillColor=WHITE))

    return drawing

# ── COVER PAGE ─────────────────────────────────────────────────────────────────
def cover_page(styles):
    story = []

    # Full-bleed navy header block (simulated with a table)
    cover_content = [
        [Paragraph("LAP — TAT Reduction", styles['cover_title'])],
        [Paragraph("Field Observations &amp; Problem Analysis", styles['cover_sub'])],
        [Spacer(1, 0.4*cm)],
        [Paragraph("Prepared by: Aryan Mahure, Product Manager — LAP", styles['cover_meta'])],
        [Paragraph("For: CPO &amp; Director of Product", styles['cover_meta'])],
        [Paragraph("Date: June 2026", styles['cover_meta'])],
        [Spacer(1, 0.6*cm)],
        [Paragraph(
            "A ground-up problem analysis of what is causing TAT inflation across the full LAP "
            "funnel — from the sales mobile app through to post-disbursement. Grounded in direct "
            "field observation. Includes a prioritised problem inventory and realistic AI intervention directions.",
            ParagraphStyle('cover_body', fontName='Helvetica', fontSize=10.5,
                           textColor=colors.HexColor('#B8CCEC'), leading=16)
        )],
    ]

    tbl = Table([[row[0]] for row in cover_content],
                colWidths=[PAGE_W - 2*MARGIN])
    tbl.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), NAVY),
        ('TOPPADDING', (0,0), (-1,-1), 6),
        ('BOTTOMPADDING', (0,0), (-1,-1), 6),
        ('LEFTPADDING', (0,0), (-1,-1), 24),
        ('RIGHTPADDING', (0,0), (-1,-1), 24),
        ('ROWBACKGROUNDS', (0,0), (-1,-1), [NAVY]),
    ]))

    # Wrap in outer table with navy top stripe extending
    outer = Table([[tbl]], colWidths=[PAGE_W - 2*MARGIN])
    outer.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), NAVY),
        ('TOPPADDING', (0,0), (-1,-1), 40),
        ('BOTTOMPADDING', (0,0), (-1,-1), 40),
        ('LEFTPADDING', (0,0), (-1,-1), 0),
        ('RIGHTPADDING', (0,0), (-1,-1), 0),
    ]))

    story.append(outer)
    story.append(sp(1.2))

    # Key metrics strip
    metrics = [
        ["30–60 days", "Typical TAT"],
        ["10–20 days", "From query loops alone"],
        ["2–3 cycles", "Avg query rounds per case"],
        ["6 problems", "Field-observed"],
    ]
    metric_cells = [[
        Table([[
            Paragraph(m[0], ParagraphStyle('m1', fontName='Helvetica-Bold',
                      fontSize=18, textColor=ORANGE, leading=22)),
            Paragraph(m[1], ParagraphStyle('m2', fontName='Helvetica',
                      fontSize=8.5, textColor=TEXT_GREY, leading=12)),
        ]], colWidths=[(PAGE_W - 2*MARGIN)/4 - 6])
        for m in metrics
    ]]

    metric_tbl = Table(metric_cells, colWidths=[(PAGE_W - 2*MARGIN)/4]*4)
    metric_tbl.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), LIGHT_BG),
        ('BOX', (0,0), (-1,-1), 0.5, DIVIDER),
        ('INNERGRID', (0,0), (-1,-1), 0.5, DIVIDER),
        ('TOPPADDING', (0,0), (-1,-1), 14),
        ('BOTTOMPADDING', (0,0), (-1,-1), 14),
        ('LEFTPADDING', (0,0), (-1,-1), 16),
        ('RIGHTPADDING', (0,0), (-1,-1), 16),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
    ]))
    story.append(metric_tbl)
    story.append(PageBreak())
    return story

# ── EXECUTIVE SUMMARY ──────────────────────────────────────────────────────────
def executive_summary(styles):
    story = []
    story += section_header("Executive Summary", styles,
                             "Where TAT is actually bleeding — and what's causing it")

    story.append(p(
        "LAP loan processing takes <b>30–60 days</b> end to end. The largest single controllable "
        "contributor to that TAT is not the underwriting itself — it is the <b>query loop</b>: "
        "2–3 rounds of back-and-forth between Credit and Sales, each consuming 4–6 elapsed days "
        "on what is at most 1 day of actual work. That loop alone accounts for an estimated "
        "<b>10–20 days</b> of avoidable delay in a typical case.",
        styles['body']))

    story.append(p(
        "The root cause of that loop sits upstream: bad data enters at the sales stage because "
        "Sales Executives don't know what Credit needs and are incentivised to move fast, not "
        "accurately. Every query that Credit raises at Stage 2A was largely manufactured at "
        "Stage 0 or pre-LOS. Fix data quality at login, and query volume drops. Fix the query "
        "mechanics, and the cases that do generate queries resolve faster. These two moves "
        "together are the highest-leverage TAT intervention available.",
        styles['body']))

    story.append(p(
        "The second major TAT driver is <b>vendor parallel track delay</b> — Legal (Stage 3B) "
        "and Technical (Stage 3C) reports each take 7–14 days, are externally managed, and have "
        "no in-system visibility into their progress. Delays are discovered after the fact. "
        "The third driver is the <b>document upload and checking chain</b> (Stages 8–11), "
        "where the same documents are manually re-reviewed at 8–10 separate checkpoints across "
        "the workflow, consuming reviewer time on mechanical judgment rather than genuine exceptions.",
        styles['body']))

    story.append(sp(0.5))

    # TAT chart
    chart_title = p("Estimated TAT by Process Component (days)", styles['label'])
    story.append(chart_title)
    story.append(tat_chart())
    story.append(p(
        "Note: Query loop TAT is estimated at 4–6 days × 2–3 cycles. "
        "Vendor track estimates are based on typical Legal and Technical report turnaround. "
        "These are directional — actual data by stage is a recommended next step.",
        styles['body_grey']))

    story.append(PageBreak())
    return story

# ── FIELD OBSERVATIONS ─────────────────────────────────────────────────────────
def field_observations(styles):
    story = []
    story += section_header("What I Observed on the Ground",
                             styles, "Delhi branch visit — Sales SM, CPA, Branch Credit Manager")

    observations = [
        {
            "n": "01",
            "title": "The Credit Manager Was Doing Live Document Archaeology During the PD",
            "body": (
                "During the Personal Discussion with a customer, the CM had to open an Excel "
                "sheet, navigate to multiple sections, then open three separate documents in "
                "sequence before being able to ask each relevant question. There was no single "
                "screen that brought together the technical valuation, legal report status, "
                "CIBIL summary, and banking analysis simultaneously. The CM was holding "
                "fragmented information across multiple open files and formulating questions "
                "on the fly, in front of the customer."
            ),
            "reveals": (
                "The new LOS has digitised every data point but has not consolidated them into "
                "a decision-ready view. Stage 1 (Login Acceptance) alone has 10+ navigation tabs. "
                "The CM's ability to ask sharp, targeted questions at the PD — the most critical "
                "credit quality moment — is directly constrained by how quickly they can piece "
                "together the full picture. A newer CM or an unfamiliar case type compounds this "
                "significantly, feeding directly into underwriting quality and, ultimately, "
                "default risk."
            ),
        },
        {
            "n": "02",
            "title": "Resolved Queries Were Sitting Idle — CM Attention Had Already Moved On",
            "body": (
                "A Sales Executive described having to call the Credit Manager three separate "
                "times after already submitting the response to a raised query. The query was "
                "answered. The documents were uploaded. The case was ready to move. But the CM's "
                "attention had shifted to other active cases, and the resolved query was not "
                "surfaced in any priority view. The SE's only lever was repeated personal "
                "follow-up — calls, then messages, then walking to the credit desk."
            ),
            "reveals": (
                "The query module has no closure signal. When Sales resolves a query and submits "
                "the response, the system does not notify the CM or reprioritise the case in "
                "their queue. Resolution and action are decoupled. This means every query "
                "consumes not just the time to resolve it — but also the time to get the CM "
                "to notice it has been resolved. A 1-day resolution becomes a 4–6 day elapsed "
                "wait, not because the work is hard but because there is no mechanism to close "
                "the loop."
            ),
        },
        {
            "n": "03",
            "title": "A Valuation Dispute Triggered a Physical Dealer Visit That InCred's Own Data Could Have Resolved",
            "body": (
                "The property value stated by the customer during the PD did not match the "
                "Technical Report (Stage 3C). To resolve the discrepancy, the Sales Executive "
                "and Credit Manager physically visited a nearby property dealer to gather local "
                "market comparables. That number also mismatched the Technical Report. The team "
                "then raised a formal query to challenge the Technical Report — adding a full "
                "additional day to the case. The entire resolution cycle took over two days for "
                "what was ultimately a triangulation exercise."
            ),
            "reveals": (
                "InCred holds historical valuation data across a large number of properties. "
                "That data was not available to the CM at the moment of discrepancy. The "
                "CM's instinct to triangulate the area rate was correct credit practice — "
                "the execution was avoidable legwork. This is a data availability problem, "
                "not a process problem. The answer was likely in InCred's own systems; "
                "the problem is that it was not surfaced at the point of need."
            ),
        },
        {
            "n": "04",
            "title": "No One Could See Who Owned a Query or When It Was Due",
            "body": (
                "When querying how to track a pending case, neither the Sales Manager nor the "
                "Credit Manager could point to a screen showing who currently held the query, "
                "what the expected response time was, or whether it was overdue. The query "
                "existed in the system but was effectively anonymous — no name attached, "
                "no deadline displayed. The only way to find out who was holding the ball "
                "was to ask around. The branch manager had no way to escalate because "
                "there was nothing to escalate to."
            ),
            "reveals": (
                "Escalation is structurally impossible without ownership visibility. A manager "
                "who wants to prioritise a high-value case or unblock a stuck query cannot do "
                "so — they cannot even confirm whether the delay is on the Sales side or the "
                "Credit side. This is why personal pressure is the only available substitute "
                "for accountability. It also means that query SLAs, even if added, would have "
                "no enforcement mechanism — because no one can see whose SLA is breaching."
            ),
        },
        {
            "n": "05",
            "title": "The Credit Manager's Own Diagnosis: Most Bad Input Comes From Sales — Unprompted",
            "body": (
                "Without being asked specifically about data quality, the Branch Credit Manager "
                "volunteered that the majority of query-causing problems they encounter originate "
                "at the sales stage. Their phrasing was direct: Sales doesn't know what we need "
                "and they're in a hurry to log the case. The CM noted that experienced SEs learn "
                "over time — by trial and error, through repeated queries — what Credit expects. "
                "New SEs or those under pressure repeat the same mistakes across multiple cases."
            ),
            "reveals": (
                "This is not a training gap that can be closed with a one-time session. "
                "It is a structural feedback loop problem: Sales gets no signal at the point "
                "of data capture about what Credit will need. The signal only arrives 2–3 weeks "
                "later, in the form of a query — by which time the case is already in the "
                "pipeline and the damage is done. The correct intervention is in-context "
                "guidance at the moment of capture, not retrospective training."
            ),
        },
    ]

    for obs in observations:
        row = [
            # Number column
            Table([[p(obs["n"], styles['number_label'])]],
                  colWidths=[1.4*cm]),
            # Content column
            Table([
                [p(obs["title"], styles['obs_title'])],
                [p(obs["body"], styles['body'])],
                [sp(0.2)],
                [colored_box(
                    [["<b>What this reveals:</b> " + obs["reveals"], "callout"]],
                    bg=colors.HexColor('#EEF2FF'),
                    border_color=ACCENT_BLUE,
                    styles=styles,
                    left_accent=ACCENT_BLUE,
                    width=CONTENT_W - 1.6*cm - 6,
                )],
            ], colWidths=[PAGE_W - 2*MARGIN - 1.6*cm]),
        ]
        tbl = Table([row], colWidths=[1.4*cm, PAGE_W - 2*MARGIN - 1.6*cm])
        tbl.setStyle(TableStyle([
            ('VALIGN', (0,0), (-1,-1), 'TOP'),
            ('TOPPADDING', (0,0), (-1,-1), 0),
            ('BOTTOMPADDING', (0,0), (-1,-1), 0),
            ('LEFTPADDING', (0,0), (-1,-1), 0),
            ('RIGHTPADDING', (0,0), (-1,-1), 0),
        ]))
        story.append(KeepTogether([tbl, sp(0.4), hr()]))

    story.append(PageBreak())
    return story

# ── PROBLEM INVENTORY ──────────────────────────────────────────────────────────
def problem_row(num, name, stage, who, workaround, tat_impact, detail, severity, styles):
    sev_colors = {
        'CRITICAL': (CRITICAL_BG, CRITICAL),
        'HIGH':     (HIGH_BG, HIGH),
        'MEDIUM':   (MEDIUM_BG, MEDIUM),
    }
    bg, fg = sev_colors[severity]
    tag_style = styles[f'tag_{severity.lower()}']

    header_row = [
        p(f"<b>#{num}</b>", ParagraphStyle('pn', fontName='Helvetica-Bold',
          fontSize=9, textColor=fg)),
        p(f"<b>{name}</b>", ParagraphStyle('pname', fontName='Helvetica-Bold',
          fontSize=10, textColor=NAVY, leading=14)),
        p(f"● {severity}", tag_style),
    ]

    detail_data = [
        ["WHAT'S HAPPENING",   detail],
        ["STAGE / ROLE",       stage],
        ["WHO FEELS IT",       who],
        ["CURRENT WORKAROUND", workaround],
        ["TAT IMPACT",         tat_impact],
    ]

    detail_rows = []
    for label, value in detail_data:
        detail_rows.append([
            p(label, styles['label']),
            p(value, styles['value']),
        ])

    detail_tbl = Table(detail_rows, colWidths=[3.8*cm, INNER_W - 3.8*cm])
    detail_tbl.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('TOPPADDING', (0,0), (-1,-1), 2),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2),
        ('LEFTPADDING', (0,0), (-1,-1), 0),
        ('RIGHTPADDING', (0,0), (-1,-1), 0),
    ]))

    header_tbl = Table([header_row], colWidths=[1.5*cm, CONTENT_W - 1.5*cm - 2.8*cm, 2.8*cm])
    header_tbl.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), bg),
        ('TOPPADDING', (0,0), (-1,-1), 8),
        ('BOTTOMPADDING', (0,0), (-1,-1), 8),
        ('LEFTPADDING', (0,0), (-1,-1), 10),
        ('RIGHTPADDING', (0,0), (-1,-1), 10),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('LINEBEFORE', (0,0), (0,-1), 5, fg),
    ]))

    outer = Table([
        [header_tbl],
        [Table([[detail_tbl]], colWidths=[PAGE_W - 2*MARGIN],
               style=TableStyle([
                   ('BACKGROUND', (0,0), (-1,-1), WHITE),
                   ('BOX', (0,0), (-1,-1), 0.5, DIVIDER),
                   ('TOPPADDING', (0,0), (-1,-1), 10),
                   ('BOTTOMPADDING', (0,0), (-1,-1), 10),
                   ('LEFTPADDING', (0,0), (-1,-1), 14),
                   ('RIGHTPADDING', (0,0), (-1,-1), 14),
               ]))],
    ], colWidths=[PAGE_W - 2*MARGIN])
    outer.setStyle(TableStyle([
        ('TOPPADDING', (0,0), (-1,-1), 0),
        ('BOTTOMPADDING', (0,0), (-1,-1), 0),
        ('LEFTPADDING', (0,0), (-1,-1), 0),
        ('RIGHTPADDING', (0,0), (-1,-1), 0),
    ]))
    return KeepTogether([outer, sp(0.35)])

def problem_inventory(styles):
    story = []
    story += section_header("Full Problem Inventory — Prioritised by TAT Impact", styles,
                             "Covers the complete funnel: pre-LOS mobile app through post-disbursement")

    # Tier legend
    legend_data = [[
        p("● CRITICAL  High TAT impact, affects most cases", styles['tag_critical']),
        p("● HIGH  Meaningful TAT contributor, significant share of cases", styles['tag_high']),
        p("● MEDIUM  Real friction, lower frequency or per-case impact", styles['tag_medium']),
    ]]
    legend = Table(legend_data, colWidths=[(PAGE_W-2*MARGIN)/3]*3)
    legend.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), LIGHT_BG),
        ('BOX', (0,0), (-1,-1), 0.5, DIVIDER),
        ('TOPPADDING', (0,0), (-1,-1), 8),
        ('BOTTOMPADDING', (0,0), (-1,-1), 8),
        ('LEFTPADDING', (0,0), (-1,-1), 12),
    ]))
    story.append(legend)
    story.append(sp(0.5))

    problems = [
        # CRITICAL
        dict(num="C1", severity="CRITICAL",
             name="Sales Executives Don't Know What Credit Needs at the Point of Data Capture",
             stage="Pre-LOS Stages 1–18, LOS Stage 0 / Sales Executive, Sales Manager",
             who="Credit Manager (receives bad input, raises queries), Sales Executive (blamed without knowing what 'good' looks like), Customer (repeated document asks)",
             workaround="Credit absorbs cost downstream via iterative query cycles. Experienced CMs learn to anticipate common gaps over time. New SEs repeat the same mistakes across multiple cases.",
             tat_impact="Manufactures 2–3 query cycles per case. At 4–6 days per cycle, this is 8–18 days of avoidable delay — the root cause of the single largest TAT contributor.",
             detail="SEs use the mobile app to capture the application under pressure to move fast and log the case. There is no in-context guidance showing what Credit will need downstream. At Stage 13 (Property Documents), any file can be uploaded with no automated validation — wrong document types pass through 18 mobile stages and BM approval before surfacing as a problem at Legal or Technical review weeks later. At Stage 0 in LOS, the Sales Manager recreates the submission without a credit-lens checklist. The incentive structure rewards speed-to-login, not completeness."),

        dict(num="C2", severity="CRITICAL",
             name="Query Loops Have No SLA — 1 Day of Work Takes 4–6 Elapsed Days",
             stage="Stage 2A ↔ Sales Query Module / Credit Manager, Sales Manager",
             who="Sales Executive (only lever is personal pressure), Credit Manager (attention has moved on), Customer (waits without knowing why)",
             workaround="Sales manually follows up — calls, WhatsApp messages, physically walking to the credit desk — repeatedly per query until CM acts.",
             tat_impact="4–6 days elapsed per query cycle vs. 1 day of actual resolution work. Across 2–3 query cycles a case typically sees, this is 8–18 days of pure wait time.",
             detail="When the Credit Manager raises a query at Stage 2A, the case routes back to Sales. There is no defined window for response on either side — neither the party raising nor the party receiving has an SLA. Each works the query on their own schedule, in between other active cases. The query can sit open for days before Sales even sees it. When Sales resolves and submits the response, the CM receives no automatic signal — the resolved query is not surfaced in any priority view. The CM has to be chased manually before they look at an already-closed query."),

        dict(num="C3", severity="CRITICAL",
             name="No Query Ownership Visibility — Escalation Is Structurally Impossible",
             stage="Query Module / Sales Manager, Credit Manager, Branch Manager",
             who="Both Sales and Credit (can't tell whose action is pending), Branch Manager (cannot escalate what they cannot see)",
             workaround="Asking around to find who is holding the query. Personal pressure is the only substitute for accountability.",
             tat_impact="Extends every query cycle. Without ownership, SLAs have no enforcement mechanism. Escalation — which could cut resolution time significantly — is not possible.",
             detail="When a query is raised, no name is attached and no deadline is displayed. Neither party can see who currently holds the ball or when it is due. A Branch Manager trying to unblock a high-value case has no view of which queries are pending on which cases, in whose queue, or for how long. This means that even if SLAs were added to the system, they would be unenforceable — because the person breaching the SLA is invisible. The structural outcome is that chasing is the only available substitute for accountability."),

        dict(num="C4", severity="CRITICAL",
             name="Resolved Queries Don't Auto-Surface to the Credit Manager",
             stage="Query Module / Credit Manager",
             who="Sales Executive (has done the work, still has to chase), Credit Manager (missed signal), Customer (waits on an already-resolved issue)",
             workaround="Sales follows up multiple times by phone and in-person until CM notices the resolved query and acts.",
             tat_impact="Adds 1–3 additional days to each query cycle even after resolution is complete. The work is done; the case still doesn't move.",
             detail="The query module decouples resolution from action. When Sales resolves a query and submits the response, the Credit Manager's queue does not reflect this change in priority. The resolved query sits in the same place it was before — there is no notification, no queue reprioritisation, no flag. The CM must be informed through a separate, manual channel before they return to the case. This means the act of following up — not the act of resolving — is what actually moves the case forward."),

        dict(num="C5", severity="CRITICAL",
             name="Legal Report (Stage 3B) Has No Internal Progress Visibility — Delays Are Discovered Late",
             stage="Stage 3B / Legal Vendor, BCM",
             who="BCM (discovers delay when they check, not when it happens), Credit Checker (may proceed with incomplete picture), Customer (waits on an external dependency they don't know about)",
             workaround="BCM periodically checks with the Legal Vendor via phone or email. No system-level tracking.",
             tat_impact="Legal reports typically take 7–14 days. No early warning means delays are discovered after they have already compounded. Also gates Stage 7 (First Tranche), so a delayed 3B holds the entire downstream document chain.",
             detail="Legal Report upload (Stage 3B) is assigned to an external Legal Vendor. Once the BCM initiates the track at Stage 2A, there is no in-system view of where the vendor is in their process. The vendor's only system actions are Complete Stage or Re-assign — there is no status update, no progress flag, no estimated completion. If the vendor encounters a complex title chain or needs additional documents, this is communicated by phone or email with no system record. The BCM discovers the delay when they check — not when it happens. Since 3B is a hard dependency for Stage 7 and Stage 8B, a delayed legal report holds the entire downstream workflow."),

        dict(num="C6", severity="CRITICAL",
             name="Technical Report (Stage 3C) Requires an External Physical Site Visit — Delays Are Opaque",
             stage="Stage 3C / Technical Vendor, BCM, Credit Checker",
             who="BCM (waiting blind), Credit Checker (cannot issue Final Sanction until 3C is done), Customer (waits on external dependency)",
             workaround="BCM follows up with Technical Vendor via phone. No system-level escalation mechanism.",
             tat_impact="Technical reports typically take 7–14 days. Since 3C is the hard dependency for Final Sanction at Stage 4, a delayed Technical Report directly delays the sanction decision and everything that follows.",
             detail="The Technical Valuer must physically visit the property before uploading their report. Once initiated from Stage 2A, the BCM has no in-system view of the vendor's progress — no visit confirmation, no draft valuation signal, no estimated upload date. Adverse findings (low valuation, construction issues, encroachment) are communicated via phone or email with no automatic system alert. The vendor's only in-system action is Complete Stage — which marks it done regardless of the finding quality. If the Technical Report comes back with a valuation significantly below the customer-stated value, the BCM discovers this when they read the completed report, not when the vendor identifies the discrepancy."),

        # HIGH
        dict(num="H1", severity="HIGH",
             name="Property Documents at Pre-LOS Stage 13 Have No Automated Validation",
             stage="Pre-LOS Stage 13 / Sales Executive",
             who="Legal Vendor (receives irrelevant documents weeks in), Technical Vendor (same), BCM (raises a query to correct)",
             workaround="SE uploads whatever is available. Incorrect documents are caught by Legal or Technical teams weeks into the process.",
             tat_impact="Wrong property documents pass through 18 mobile stages, BM approval, LOS Stage 0, and Login Acceptance before surfacing as a query at Stage 3B or 3C — 2–4 weeks into the process. At that point, correction is a full query cycle.",
             detail="At pre-LOS Stage 13, the SE uploads property documents. The system accepts any file type with no automated check on whether the uploaded document is the right type (Parent Document vs. Route Map vs. Plan Approval), whether it is legible, or whether it matches the property type selected. An SE under time pressure uploads what they have. There is no relevance signal. Documents accepted at Stage 13 flow into the LOS and are not independently validated until the Legal or Technical Vendor reviews them — at which point the case is already weeks into the pipeline."),

        dict(num="H2", severity="HIGH",
             name="Vendor Adverse Findings Travel Out-of-Band — No In-System Flag or Alert",
             stage="Stages 3B and 3C / Legal Vendor, Technical Vendor",
             who="BCM (may miss a phone call or email), Credit Checker (may sanction without knowing about an adverse finding), the business (credit risk)",
             workaround="Vendor calls or emails the BCM with their concern. BCM acts on it manually.",
             tat_impact="An adverse legal finding or low technical valuation that should immediately pause the case can sit in an email inbox for hours or days without triggering any workflow action. If BCM misses the communication, the case may proceed past Stage 4 with an unactioned adverse finding.",
             detail="Legal (3B) and Technical (3C) vendors have no Reject action in the system. Their only available actions are Complete Stage or Re-assign. If the Legal Vendor finds an encumbrance on the title, a pending court case, or a missing link in the title chain — their in-system option is to mark the stage complete, then communicate the issue separately via phone or email. There is no automatic system alert, no case flag, no escalation trigger. The most consequential information in the process travels through the least reliable channel."),

        dict(num="H3", severity="HIGH",
             name="Valuation Discrepancies Require Physical Dealer Visits When InCred's Own Data Could Resolve Them",
             stage="Stage 3C, Stage 2A, Stage 4 / BCM, Sales Executive, Credit Checker",
             who="BCM and SE (physical detour + query cycle), Customer (waits while dispute plays out)",
             workaround="Physical visit to a nearby property dealer to gather local comparables, followed by a formal query to challenge the Technical Report.",
             tat_impact="2+ days per dispute — physical visit plus a query cycle. For a problem that is largely a data availability gap, not a genuine uncertainty.",
             detail="When the customer-stated property value does not match the Technical Report, the current resolution process requires the BCM and/or SE to physically visit local property dealers to gather area comparables. This introduces scheduling dependency, travel time, and the quality inconsistency of an ad-hoc dealer conversation. InCred holds historical valuation data across a large number of disbursed LAP cases — each of which includes a verified technical valuation for a specific property and area. That data is not surfaced to the CM at the point of discrepancy, making every valuation dispute a fresh field investigation rather than a data lookup."),

        dict(num="H4", severity="HIGH",
             name="No Unified Case Summary for the Credit Manager at the Moment of Personal Discussion",
             stage="Stage 2A / BCM",
             who="Credit Manager (fragmented attention at most critical decision moment), the business (credit quality and default risk)",
             workaround="CM opens files sequentially — Excel, legal report, technical report, bank analysis — and holds fragmented information in their head while formulating questions in front of the customer.",
             tat_impact="Slower PD, weaker questioning, potential follow-up queries post-PD. Also a credit quality risk — the PD is where underwriting judgment is formed.",
             detail="The Personal Discussion (PD) is the customer-facing interview that determines the quality of credit underwriting. At this moment, the CM needs simultaneous access to: the property valuation and technical findings, legal report status, CIBIL and bureau summary, banking analysis (income, FOIR, LTV), and any open queries or flags. Currently, none of these are presented in a single consolidated view. The new LOS has 10+ navigation tabs at Stage 1 alone. This has been confirmed as unsolved in the current LOS build — information has been digitised but not synthesised for decision-making."),

        dict(num="H5", severity="HIGH",
             name="Sales Rate & Insurance Checker Has Up to 3 Sequential Human Queues for Deviation Cases",
             stage="Stages 6A1 → 6A2 → 6A3 / SH, ZSM, BH",
             who="Sales Manager (case stuck in queues they can't accelerate), BCM (blocked from Stage 7), Customer (waiting for a rate decision that was nominally made at Stage 4)",
             workaround="Sales Manager follows up with each level of the hierarchy separately.",
             tat_impact="A deviation case waits in up to 3 sequential human queues. Each queue adds an unpredictable wait. This entire delay registers as 'Stage 6A duration' in the system, masking the real cause.",
             detail="Stage 6A is split into three sub-stages: 6A1 (Senior Head / SH), 6A2 (Zonal Sales Manager), and 6A3 (Branch Head). For deviation cases — non-standard ROI, special terms, or significant insurance additions — the file moves sequentially through these queues. The SH can approve or escalate to ZSM; ZSM can approve or escalate to BH; BH is the terminal approver. Each escalation is a fresh handoff to a new queue. In a product like LAP where ROI negotiation is a standard part of the sales process, deviation cases are not the exception — they are a significant share of the portfolio."),

        dict(num="H6", severity="HIGH",
             name="Stage 7 Hard Gate on Pre-RCU + Legal Creates a Compound Wait Before Disbursement Structuring",
             stage="Stage 7 / BCM — blocked until Stage 3A and Stage 3B both complete",
             who="BCM (cannot begin tranche structuring), Sales (case appears stuck post-sanction), Customer (disbursal appears delayed after sanction was issued)",
             workaround="BCM waits. No parallel work possible on Stage 7 tasks while 3A or 3B is pending.",
             tat_impact="If Legal (3B) or Pre-RCU (3A) is slow, the entire downstream document upload chain (8A, 8B, 9A, 9B) waits — regardless of credit readiness. A single delayed parallel track holds multiple downstream stages.",
             detail="Stage 7 (First Tranche Details Addition) will not open until both Stage 3A (Pre-RCU) and Stage 3B (Legal Report) are confirmed complete. Even if Final Sanction has been issued at Stage 4 and Stage 6A has been cleared, Stage 7 remains locked. Since Stage 7 triggers Stages 8A and 8B in parallel, a delayed 3A or 3B cascades into the entire document upload and checking chain. The Sales Manager and BCM see a case that has been sanctioned but is not moving — with no visibility into which parallel track is holding it."),

        dict(num="H7", severity="HIGH",
             name="Manual Document Checking Repeated Across 8–10 Checker Stages",
             stage="Stages 1, 3A, 9A, 9B, 10, 11, OTC1C, OTC1D, OTC2, POD1C, POD1D, POD2 / All checker roles",
             who="CPA, BCM, Senior Credit Manager, RCU Manager, Branch Ops Manager, Hub Ops Manager",
             workaround="Manual review of every document at every stage. Same binary judgment made repeatedly: is this the right document? Is it complete? Is it legible?",
             tat_impact="Cumulative velocity drag across the entire flow. Reviewers spending time on mechanical pass-throughs rather than genuine exceptions. Slower checker throughput across all cases.",
             detail="Every checker stage in the LAP flow requires a reviewer to manually assess each uploaded document for type correctness, completeness, and legibility. This is the same judgment made at Stage 1 (CPA), again at Stage 9A (Credit Doc Checker), again at Stage 9B (Post-RCU), again at Stage 10 (Branch Ops), and again at Stage 11 (Hub Ops) — plus all OTC and PDD checker stages post-disbursement. The bulk of documents are correct and acceptable — they represent routine pass-throughs. These consume the majority of reviewer time at each stage, leaving less attention for the genuine exceptions that actually need a human eye."),

        dict(num="H8", severity="HIGH",
             name="BCM Is the Responsible Role Across 8 Stages — A Capacity Bottleneck With Multi-Track Impact",
             stage="Stages 2A, 6B, 7, 8B, OTC1B, T1, P1, POD1B / BCM",
             who="BCM (overloaded), Sales (waiting for BCM actions across multiple stages simultaneously), all cases in BCM's portfolio",
             workaround="None — BCM works through the queue as capacity allows.",
             tat_impact="A BCM capacity constraint doesn't delay one stage — it creates correlated drag across multiple parallel tracks simultaneously. TAT data shows individual stage delays but doesn't surface the BCM as the common bottleneck.",
             detail="The Branch Credit Manager is the responsible role at 8 distinct stage touchpoints: Stage 2A (credit underwriting), Stage 6B (credit reconsideration), Stage 7 (tranche details), Stage 8B (credit document upload), OTC1B (OTC credit upload post-disbursement), T1 (subsequent tranche addition), P1 (physical file dispatch), and POD1B (PDD credit upload). The workflow design assumes BCM is available for all of these concurrently. On the ground, BCM is one person or a small team managing a live portfolio — and when a BCM's queue is backed up at Stage 2A for new cases, it simultaneously slows Stage 8B for cases in document upload, and POD1B for already-disbursed cases."),

        dict(num="H9", severity="HIGH",
             name="The Customer Has No Visibility Into Their Application Status Across the Entire 30–60 Day Journey",
             stage="End-to-end / Customer",
             who="Customer (information vacuum), Sales Executive (becomes de facto status call center), trust in InCred as an institution",
             workaround="Customer calls the SE repeatedly. SE checks with the Credit team. Information is passed back manually, often inaccurately.",
             tat_impact="Customer-facing TAT perception is worse than actual TAT. Silence from InCred is indistinguishable from 'something has gone wrong.' Dropout risk increases the longer the customer goes without a status update.",
             detail="Across the entire LAP process — 18 pre-LOS stages, BM approval, 38 LOS stages, and post-disbursement tracks — there is no customer-facing status view, no milestone notification, and no proactive communication mechanism. The customer's only information channel is the SE or RM, who themselves may not know the current stage or why the case is delayed. A customer who has pledged their property as collateral and is waiting 30–60 days for disbursement experiences this as a prolonged silence from an institution they've handed their most significant asset to. Trust — the stated core currency of this product — erodes with every day of silence."),

        dict(num="H10", severity="HIGH",
             name="CERSAI Registration Is Manual With a 30-Day Regulatory Deadline Post-Disbursement",
             stage="Stage C / Daily Receipts / CERSAI Manager",
             who="Operations team (manual process, compliance risk), the business (SARFAESI enforcement risk if missed)",
             workaround="Manual registration process managed by the Daily Receipts team. No automated trigger or progress tracking.",
             tat_impact="Compliance risk rather than TAT — but a missed CERSAI deadline within 30 days of disbursement creates regulatory exposure. No automated safeguard currently exists.",
             detail="CERSAI (Central Registry of Securitisation Asset Reconstruction and Security Interest) registration is mandatory for all LAP loans. It registers the charge on the property and is required under SARFAESI regulations within 30 days of disbursement. Currently this is a standalone manual stage (Stage C) assigned to the Daily Receipts team, triggered from Stage 11. There is no automated escalation if the 30-day deadline is approaching, no system-level tracking of registration status, and no alert if the deadline is missed. In a portfolio of active disbursements, manual tracking of 30-day windows across all cases is a compliance risk."),

        # MEDIUM
        dict(num="M1", severity="MEDIUM",
             name="Sales Branch Manager Approval Queue Is Invisible to LOS TAT Metrics",
             stage="Pre-LOS Stage 18 → LOS Stage 0 / Sales Branch Manager",
             who="Sales Executive (case submitted but can't progress), Management (TAT data is structurally incomplete)",
             workaround="SE follows up with BM directly.",
             tat_impact="Wait time before LOS entry is unmeasured. TAT optimisation based on LOS data is working on an incomplete picture. A slow BM creates delay that shows as zero in the data.",
             detail="After the SE submits the application at pre-LOS Stage 18, it enters the Sales Branch Manager's queue for in-app approval. This approval is mandatory — without it, the case cannot enter Login Acceptance in the LOS. The wait in the BM's queue does not appear anywhere in LOS data. It registers as the case simply not yet having reached Stage 0. For operations and credit teams whose efficiency is measured from Stage 0 onwards, this pre-entry wait is invisible — but it is real."),

        dict(num="M2", severity="MEDIUM",
             name="Mobile Number Permanently Locked After CIBIL Pull — Data Entry Error Costs a Full Restart",
             stage="Pre-LOS Stage 2–3 / Sales Executive",
             who="Sales Executive (forced to restart application), Customer (has to go through consent flow again), Operations (ghost application in pipeline)",
             workaround="None. Application must be started fresh. The original application with the wrong number remains in the system as an abandoned record.",
             tat_impact="Low frequency but high cost per occurrence — full application restart, wasted CIBIL pull, and a ghost application in the pipeline.",
             detail="The mobile number entered at pre-LOS Stage 2 is permanently frozen after the CIBIL pull at Stage 3 — the moment the Application Number is generated. This is a hard system constraint with no override path, not even for backend tech. A single data entry error by the SE (transposed digit, customer's alternate number) forces a completely fresh application from Stage 1, invalidating all the data captured in Stages 1–2 and wasting the CIBIL pull cost. The abandoned application also remains in the system, potentially creating duplicate records."),

        dict(num="M3", severity="MEDIUM",
             name="Bank Statement Collection Degrades Progressively Through Three Fallback Levels",
             stage="Pre-LOS Stage 10 / Sales Executive",
             who="BCM (receives lower-quality financial data), Credit Checker (questions the income analysis), Customer (potentially asked to provide additional proof)",
             workaround="SE falls through the cascade: AA → Manual PDF Upload → Manual Entry of account details only.",
             tat_impact="Degraded bank statement data at entry increases the probability of income-related queries at Stage 2A. Each query is a 4–6 day cycle.",
             detail="Pre-LOS Stage 10 captures bank account details and statements through three methods in cascading quality: Account Aggregator (AA) is the preferred method, fetching digitally verified statements directly from the bank. If AA fails, the SE uploads a PDF or image statement manually. If the uploaded statement is not recognised as a valid bank statement by the system, the SE falls back to manual entry of account details only — with the images stored as unvalidated supporting documents. The financial data that BCM relies on for income assessment and FOIR calculation may be based on manually entered numbers with unverified supporting images."),

        dict(num="M4", severity="MEDIUM",
             name="RM Availability Is a Mandatory Dependency at Pre-LOS Stage 17",
             stage="Pre-LOS Stage 17 / Sales Executive, Relationship Manager",
             who="Sales Executive (blocked until RM is available), Customer (visit must be rescheduled), entire pre-LOS submission timeline",
             workaround="Reschedule the property and business visit. No alternative path available.",
             tat_impact="Scheduling-dependent delay before the application can even be submitted to the BM. Duration is variable and untracked.",
             detail="At pre-LOS Stage 17, the SE must conduct a physical co-visit to both the property (collateral) and the business premises with the Relationship Manager. This visit is mandatory — five geo-tagged photos are required (front of property, living room, kitchen, RM with customer at collateral, SE with customer at business). If the RM is unavailable due to other commitments, branch visits, or illness, the entire pre-LOS submission is blocked until the RM can attend. There is no alternative path, no delegation mechanism, and no partial credit for completing parts of the visit."),

        dict(num="M5", severity="MEDIUM",
             name="Financial Sanction Commits InCred Commercially Before Property Valuation Is Confirmed",
             stage="Stage 4 (Financial Sanction) / Credit Checker, BCM",
             who="BCM (has to revise terms if Technical comes back lower), Sales (manages customer expectations), Customer (made commitments against a number that may change)",
             workaround="BCM revises the CAM and Credit Checker issues a revised sanction. Customer is informed of the change.",
             tat_impact="If Technical Report valuation is significantly lower than sanctioned amount, it triggers a revision cycle — CAM revision, re-submission to Stage 4, revised sanction letter. Adds 3–5 days.",
             detail="Financial Sanction can be issued at Stage 4 when Stage 3C (Technical Report) is not yet complete. The sales team uses this letter immediately — customers share it with suppliers, use it to plan business decisions, or treat it as confirmation of loan approval. If the Technical Report subsequently returns a valuation that supports a lower LTV, the sanctioned amount must be revised downward after the customer has already factored the original number into their plans. This is a deliberate design choice (keeps sales momentum), but it creates a real expectation management risk and a potential rework cycle."),

        dict(num="M6", severity="MEDIUM",
             name="Branch Ops (Stage 10) Can Send Back to Unspecified Multiple Stages — Escalations Go Informal",
             stage="Stage 10 / Branch Ops Manager",
             who="All upstream roles (unpredictable send-back targets), Sales and Credit (unclear where the case went)",
             workaround="Branch Ops communicates send-back decisions via phone or WhatsApp. Target stage is agreed informally.",
             tat_impact="Informal escalations are slower and untracked. The case may be sent back to an incorrect stage or the intent may be misunderstood.",
             detail="Stage 10 (Branch Ops Checker) is the only stage in the entire LOS where the send_back_to_stage field is defined as 'Multiple' — no specific stage is enumerated. In practice, this means that when Branch Ops identifies a problem requiring correction, the send-back target is determined informally — communicated by phone or WhatsApp rather than through a system-defined routing rule. The case can go back to different stages depending on who decides and how the conversation goes. There is no system record of the send-back rationale, and the receiving stage may not be aware of why the case has returned."),

        dict(num="M7", severity="MEDIUM",
             name="Post-Disbursement POD Documents Restart the Full 6-Stage Review Track Per Document Batch",
             stage="POD Track (POD1A → POD1B → POD1C → POD1D → POD2 → POD3) / All post-disbursement roles",
             who="BCM (POD1B repeat load), Sales Manager (POD1A repeat load), all ops roles in the POD chain, case closure timeline",
             workaround="No alternative — every batch of documents runs the full track.",
             tat_impact="3 rounds of PDD collection = 18 stage-completions of ops work post-disbursement. Invisible in pre-disbursement TAT metrics but real capacity drain.",
             detail="The PDD/POD track is designed to loop — if all post-disbursement documents are not collected in a single batch, the entire 6-stage cycle restarts from POD1A. Post-disbursement documents like the registered mortgage deed and encumbrance certificate are structurally time-dependent — they can only be obtained after disbursement and registration processes are complete, which typically takes multiple weeks. Documents arrive in batches, not in one go. Each batch triggers: Sales upload (POD1A) → Credit upload (POD1B) → Credit check (POD1C) → RCU check (POD1D) → Branch Ops (POD2) → Central Ops (POD3). Every role in the flow is re-engaged for every batch."),

        dict(num="M8", severity="MEDIUM",
             name="Physical File Movement (P1→P2→P3) Is Entirely Offline With No Digital Tracking",
             stage="Stages P1, P2, P3 / BCM, Branch Ops, Central Ops",
             who="BCM (dispatches file, loses visibility), Branch Ops (receives file, no digital record of condition), Central Ops (final custodian)",
             workaround="Physical courier or hand delivery. No system confirmation of receipt.",
             tat_impact="Lost or delayed physical files create serious operational risk — original title documents in transit. No real-time visibility into file location.",
             detail="The physical loan file — containing original title documents, signed agreements, and property papers — moves through a three-stage custody chain: Credit team prepares and dispatches (P1), Branch Ops receives and verifies (P2), Central Ops takes final custody (P3). This entire chain is offline. There is no digital record of dispatch confirmation, transit status, or receipt acknowledgment beyond the LOS stage completion. Original documents for a customer who has pledged their property are in transit with no real-time tracking mechanism."),
    ]

    for prob in problems:
        story.append(problem_row(
            prob['num'], prob['name'], prob['stage'], prob['who'],
            prob['workaround'], prob['tat_impact'], prob['detail'],
            prob['severity'], styles
        ))

    story.append(PageBreak())
    return story

# ── AI INTERVENTIONS ───────────────────────────────────────────────────────────
def ai_card(num, title, targets, what_it_does, how_it_works, tat_benefit, feasibility, styles):
    inner = [
        [p(f"AI {num}", ParagraphStyle('ain', fontName='Helvetica-Bold',
            fontSize=8.5, textColor=AI_COLOR)),
         p(title, styles['ai_title']),
         p(f"Addresses: {targets}", ParagraphStyle('aits', fontName='Helvetica',
            fontSize=8, textColor=TEXT_GREY))],
    ]

    detail_rows = [
        ["WHAT IT DOES",     what_it_does],
        ["HOW IT WORKS",     how_it_works],
        ["TAT BENEFIT",      tat_benefit],
        ["FEASIBILITY NOTE", feasibility],
    ]

    header = Table([inner[0]], colWidths=[1.6*cm, PAGE_W-2*MARGIN-4.5*cm, 2.7*cm])
    header.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), AI_BG),
        ('TOPPADDING', (0,0), (-1,-1), 9),
        ('BOTTOMPADDING', (0,0), (-1,-1), 9),
        ('LEFTPADDING', (0,0), (-1,-1), 12),
        ('RIGHTPADDING', (0,0), (-1,-1), 10),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('LINEBEFORE', (0,0), (0,-1), 4, AI_COLOR),
    ]))

    det_rows = [[p(l, styles['label']), p(v, styles['value'])] for l, v in detail_rows]
    det_tbl = Table(det_rows, colWidths=[3.8*cm, INNER_W - 3.8*cm])
    det_tbl.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('TOPPADDING', (0,0), (-1,-1), 2),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2),
        ('LEFTPADDING', (0,0), (-1,-1), 0),
        ('RIGHTPADDING', (0,0), (-1,-1), 0),
    ]))

    body = Table([[det_tbl]], colWidths=[PAGE_W-2*MARGIN])
    body.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), WHITE),
        ('BOX', (0,0), (-1,-1), 0.5, colors.HexColor('#A5D6A7')),
        ('TOPPADDING', (0,0), (-1,-1), 10),
        ('BOTTOMPADDING', (0,0), (-1,-1), 10),
        ('LEFTPADDING', (0,0), (-1,-1), 14),
        ('RIGHTPADDING', (0,0), (-1,-1), 14),
    ]))

    outer = Table([[header], [body]], colWidths=[PAGE_W-2*MARGIN])
    outer.setStyle(TableStyle([
        ('TOPPADDING', (0,0), (-1,-1), 0),
        ('BOTTOMPADDING', (0,0), (-1,-1), 0),
        ('LEFTPADDING', (0,0), (-1,-1), 0),
        ('RIGHTPADDING', (0,0), (-1,-1), 0),
    ]))
    return KeepTogether([outer, sp(0.35)])

def ai_interventions(styles):
    story = []
    story += section_header("AI Interventions Worth Exploring", styles,
                             "Specific, realistic applications tied directly to the problems above. "
                             "Not generic — each has a defined trigger, input, and TAT benefit.")

    interventions = [
        dict(num="01", title="Submission Completeness Scoring",
             targets="C1 — Garbage at Login",
             what_it_does=(
                 "At Stage 0 or pre-LOS Stage 18 (before BM approval), scores the incoming "
                 "application on its likelihood of generating a credit query, based on patterns "
                 "from historical submissions. Surfaces specific flags to the SM before submission."
             ),
             how_it_works=(
                 "Train a classification model on historical application data and corresponding "
                 "query logs. Features: income-stated vs. FOIR implied, document completeness "
                 "signals, property type vs. documents uploaded, bank statement coverage period. "
                 "Output: a completeness risk score with specific field-level flags — "
                 "'FOIR appears high based on stated income,' 'property document type inconsistent "
                 "with property sub-type selected.' Displayed to SM at Stage 0 before submission."
             ),
             tat_benefit=(
                 "Even a 30–40% reduction in query-generating submissions eliminates 3–8 days "
                 "of query loop TAT per case affected. Given that C1 is the root cause of the "
                 "largest single TAT driver, this has compounding impact across the portfolio."
             ),
             feasibility=(
                 "Requires: historical application data with query logs, labelled by whether a "
                 "query was raised and what triggered it. InCred should have this data in the "
                 "LOS. Initial model can be rule-based (heuristics from experienced CMs) before "
                 "moving to ML. Low infrastructure dependency."
             )),

        dict(num="02", title="Automated Document Classification and Validation (IDP) at Login",
             targets="C1, H1, H7 — Garbage at Login, Unvalidated Property Docs, Manual Checking",
             what_it_does=(
                 "For every document uploaded at Stage 1 (Login Acceptance) and pre-LOS Stage 13, "
                 "automatically classifies the document type, checks if it matches what was "
                 "requested, assesses completeness and legibility, and flags exceptions for "
                 "human review. Routine correct documents pass without reviewer time."
             ),
             how_it_works=(
                 "IDP pipeline: document ingestion → OCR text extraction → document type "
                 "classification (PAN / Aadhaar / Bank Statement / Property Document / etc.) → "
                 "completeness check (are required fields present?) → legibility check (resolution, "
                 "orientation, cropping) → entity extraction (match applicant name on document to "
                 "application). Output: green/amber/red flag per document with specific reason. "
                 "Reviewer sees only amber and red items."
             ),
             tat_benefit=(
                 "Catches document issues at Stage 1 entry rather than at Stage 9A, Stage 10, or "
                 "post-disbursement checker stages — preventing documents from entering the "
                 "38-stage LOS workflow incorrectly. Reduces checker load across 8–10 downstream "
                 "touchpoints. Potentially the highest ROI automation in the workflow."
             ),
             feasibility=(
                 "IDP is a mature technology (AWS Textract, Google Document AI, Azure Form "
                 "Recognizer). Requires labelled training data of document types seen in LAP "
                 "applications. Can start with a narrow scope (PAN, Aadhaar, Bank Statement) "
                 "and expand. Medium implementation complexity, high payoff."
             )),

        dict(num="03", title="AI-Assisted Property Valuation Triangulation",
             targets="H3, C6 (partial) — Valuation Disputes, Technical Report Opacity",
             what_it_does=(
                 "At the point of valuation discrepancy — when the customer-stated value or the "
                 "Technical Report doesn't match expectations — surfaces InCred's internal "
                 "historical valuation data for comparable properties in that area. Also: when "
                 "Technical Report is uploaded at Stage 3C, auto-extracts the reported valuation "
                 "and flags significant discrepancies against historical area data."
             ),
             how_it_works=(
                 "Build an internal area-average valuation index from InCred's historical "
                 "disbursed LAP cases (property type, location pincode, built-up area, valuation "
                 "amount, date). At Stage 2A or Stage 3C review, the CM enters (or the system "
                 "reads) the property pincode and type — system returns: 'Area average for "
                 "[property type] in [pincode]: ₹X–₹Y per sq ft based on N recent InCred cases.' "
                 "Decision to challenge the Technical Report stays with the CM."
             ),
             tat_benefit=(
                 "Eliminates the physical property dealer visit for triangulation. Reduces "
                 "valuation dispute cycles by 1–2 days per occurrence. Also reduces the "
                 "window of uncertainty while waiting for Technical Report, giving CM a "
                 "reference range before the external valuation arrives."
             ),
             feasibility=(
                 "Requires: access to InCred's historical LAP disbursement data with property "
                 "location, type, area, and verified technical valuation. Data likely exists in "
                 "LMS. Index can be maintained with each new disbursement. Low ML complexity — "
                 "essentially a lookup and aggregation. High confidence in feasibility."
             )),

        dict(num="04", title="Legal Report Adverse Finding Extraction",
             targets="H2 — Vendor Adverse Findings Out-of-Band",
             what_it_does=(
                 "When the Legal Vendor uploads their report at Stage 3B, an AI layer parses "
                 "the document and extracts adverse signals — encumbrances, pending litigation, "
                 "disputed ownership, missing title chain links — surfacing them as in-system "
                 "flags on the case. Gives vendors an AI-mediated way to signal issues without "
                 "needing a 'Reject' button."
             ),
             how_it_works=(
                 "NLP extraction pipeline applied to uploaded legal report PDFs. Looks for "
                 "specific legal language patterns associated with adverse findings "
                 "(encumbrance terms, court case references, ownership dispute language, "
                 "statutory non-compliance signals). Extracted adverse flags are created as "
                 "system-level case annotations — visible to BCM and Credit Checker immediately "
                 "on report upload. Human review of the full report still required; AI flags "
                 "direct attention to the right sections."
             ),
             tat_benefit=(
                 "Adverse legal findings surface as system events immediately on report upload, "
                 "not as email attachments that may sit unread. Reduces the risk of a case "
                 "proceeding past Stage 4 with an unactioned legal problem. Saves 0.5–2 days "
                 "per adverse finding case."
             ),
             feasibility=(
                 "Legal report language is relatively standardised — trained legal NLP models "
                 "exist. Requires a corpus of InCred's legal reports (historical) for fine-tuning. "
                 "Medium complexity. False positive management is important — model should flag "
                 "conservatively (better to over-flag than miss). Can start with keyword-based "
                 "rules before moving to NLP."
             )),

        dict(num="05", title="Intelligent Query Routing, SLA Engine, and Auto-Surface",
             targets="C2, C3, C4 — Query Loop SLA, Ownership Visibility, Auto-Surface",
             what_it_does=(
                 "When a query is raised: (1) classifies the query type, (2) auto-assigns "
                 "ownership based on query type and role, (3) sets a context-appropriate SLA, "
                 "(4) monitors for SLA breach and auto-escalates to the relevant manager, "
                 "(5) auto-surfaces resolved queries to the CM's priority queue. An active "
                 "routing and accountability engine — not just a notification."
             ),
             how_it_works=(
                 "Query type classification (document-related, income-related, property-related, "
                 "CIBIL-related) using text classification on query description. Auto-assignment "
                 "rules based on query type → responsible role → specific user. SLA calibration "
                 "by query type (document correction: 24h, legal clarification: 48h, etc.). "
                 "Breach monitoring with manager notification at T-4h and T-0. On resolution "
                 "submission: CM queue is updated to surface the resolved case with a "
                 "'Response received — action required' priority flag."
             ),
             tat_benefit=(
                 "Transforms query resolution from a 4–6 day unmanaged wait to a defined, "
                 "SLA-bound process. Even reducing average resolution from 5 days to 2 days "
                 "across 2–3 query cycles saves 6–9 days per case. This is the most direct "
                 "TAT lever after reducing query volume at source."
             ),
             feasibility=(
                 "Query routing and SLA systems are standard workflow tooling — not ML-heavy. "
                 "Requires: query type taxonomy, SLA definitions by query type (to be defined "
                 "with Credit and Sales ops leads), notification infrastructure. Classification "
                 "model for query type can start as rule-based. Medium complexity, high payoff."
             )),

        dict(num="06", title="Consolidated Case Summary for Personal Discussion (AI Brief)",
             targets="H4 — Fragmented Case Summary at PD",
             what_it_does=(
                 "Before the Credit Manager conducts the Personal Discussion, generates a "
                 "single-page AI brief consolidating: property details and valuation, legal "
                 "report status and key findings, CIBIL summary and bureau flags, banking "
                 "analysis (income, FOIR, LTV, banking behaviour), and any open queries or "
                 "risk flags. One view — no tab-switching."
             ),
             how_it_works=(
                 "Data aggregation pipeline pulling from all relevant LOS sections for the "
                 "case (CIBIL data, IPF, bank account, Login Documents, CAM inputs, parallel "
                 "track status). Structured into a standardised CM brief template. "
                 "AI layer adds: FOIR and LTV calculations with ranges, flagging if either "
                 "is near limit; CIBIL behaviour summary (missed payments, high utilisation); "
                 "comparison of customer-stated vs. technical valuation; open query count "
                 "and age. Delivered as a printable / screen view at Stage 2A."
             ),
             tat_benefit=(
                 "Faster PD, sharper questioning, fewer follow-up queries raised post-PD because "
                 "the CM went in better prepared. Also a credit quality intervention — "
                 "stronger underwriting at the most important decision moment reduces downstream "
                 "credit events."
             ),
             feasibility=(
                 "This is primarily a data aggregation and UI problem, not an ML problem. "
                 "The data already exists in the LOS — it is just scattered. Template design "
                 "with Credit Managers is the critical input. AI enhancement (risk flag "
                 "generation) can be added progressively. Low-to-medium complexity. "
                 "High PM and credit team alignment required on what the brief should contain."
             )),

        dict(num="07", title="Vendor Track Progress Visibility and SLA Alerting",
             targets="C5, C6 — Legal and Technical Vendor TAT Opacity",
             what_it_does=(
                 "Provides internal real-time visibility into the progress of Legal (3B) and "
                 "Technical (3C) vendor tracks. Shows how many days each track has been open, "
                 "surfaces aging alerts when tracks approach their SLA, and auto-escalates to "
                 "the relevant ops manager when a track breaches its defined turnaround window."
             ),
             how_it_works=(
                 "Vendor-facing lightweight portal or structured status update mechanism "
                 "(could be as simple as a daily status dropdown: 'Site Visit Scheduled / "
                 "Site Visit Completed / Report In Progress / Report Uploaded'). Status "
                 "updates feed into the LOS as case-level progress signals. BCM sees current "
                 "status of each parallel track without needing to call the vendor. "
                 "Alert thresholds: Day 5 — BCM notified; Day 8 — Ops Manager notified; "
                 "Day 12 — Credit Head notified."
             ),
             tat_benefit=(
                 "Early visibility into vendor delays allows proactive escalation rather than "
                 "post-hoc discovery. Even if the underlying vendor TAT doesn't change, "
                 "BCM and ops can prepare the next stages in advance and reduce the "
                 "idle time between vendor completion and downstream stage opening."
             ),
             feasibility=(
                 "Requires: vendor engagement to adopt a status update mechanism (lowest "
                 "friction: WhatsApp bot or simple web form). Internal alerting is standard "
                 "workflow tooling. Vendor adoption is the primary challenge — incentive "
                 "framing ('faster status = faster payment processing') helps. "
                 "Low technical complexity, medium change management effort."
             )),
    ]

    for iv in interventions:
        story.append(ai_card(
            iv['num'], iv['title'], iv['targets'],
            iv['what_it_does'], iv['how_it_works'],
            iv['tat_benefit'], iv['feasibility'], styles
        ))

    story.append(PageBreak())
    return story

# ── RECOMMENDATION ─────────────────────────────────────────────────────────────
def recommendation(styles):
    story = []
    story += section_header("What I Think We Should Focus On First", styles,
                             "A prioritisation view — not a solution spec")

    story.append(p(
        "The query loop is the highest-leverage TAT intervention available — but solving it "
        "sustainably requires going one step upstream. The correct sequence is:",
        styles['body']))

    story.append(sp(0.3))

    steps = [
        ("1", "Fix What Enters at Login (C1)",
         "Reduce the garbage that generates queries in the first place. "
         "AI-assisted completeness scoring (AI 01) and document validation at Stage 0/Stage 1 "
         "(AI 02) are the tools here. This is where the query volume problem lives. "
         "Without this, every downstream fix is working on a symptom."),
        ("2", "Make Remaining Queries Accountable (C2, C3, C4)",
         "SLA, ownership visibility, and auto-surface on resolution (AI 05). "
         "Once query volume drops from Step 1, the mechanics of the remaining queries "
         "need to be tight. The combination of SLA + ownership + auto-surface is one system, "
         "not three separate features."),
        ("3", "Surface Vendor Track Delays Earlier (C5, C6)",
         "Vendor TAT (Legal and Technical, 7–14 days each) is the second largest TAT "
         "component. We can't compress the external turnaround time directly — but we can "
         "get visibility into delays 3–5 days earlier and start parallel preparation sooner. "
         "AI 07 (vendor progress visibility) enables this."),
    ]

    for n, title, desc in steps:
        row = [
            Table([[
                p(n, ParagraphStyle('sn', fontName='Helvetica-Bold',
                  fontSize=20, textColor=WHITE, leading=24)),
            ]], colWidths=[1.8*cm],
            style=TableStyle([
                ('BACKGROUND', (0,0), (-1,-1), NAVY),
                ('TOPPADDING', (0,0), (-1,-1), 10),
                ('BOTTOMPADDING', (0,0), (-1,-1), 10),
                ('LEFTPADDING', (0,0), (-1,-1), 10),
                ('RIGHTPADDING', (0,0), (-1,-1), 8),
            ])),
            Table([
                [p(title, styles['rec_title'])],
                [p(desc, styles['body'])],
            ], colWidths=[CONTENT_W - 1.8*cm],
            style=TableStyle([
                ('BACKGROUND', (0,0), (-1,-1), LIGHT_BG),
                ('TOPPADDING', (0,0), (-1,-1), 10),
                ('BOTTOMPADDING', (0,0), (-1,-1), 10),
                ('LEFTPADDING', (0,0), (-1,-1), 14),
                ('RIGHTPADDING', (0,0), (-1,-1), 12),
            ])),
        ]
        tbl = Table([row], colWidths=[1.8*cm, CONTENT_W - 1.8*cm])
        tbl.setStyle(TableStyle([
            ('VALIGN', (0,0), (-1,-1), 'TOP'),
            ('TOPPADDING', (0,0), (-1,-1), 0),
            ('BOTTOMPADDING', (0,0), (-1,-1), 0),
            ('LEFTPADDING', (0,0), (-1,-1), 0),
            ('RIGHTPADDING', (0,0), (-1,-1), 0),
        ]))
        story.append(KeepTogether([tbl, sp(0.25)]))

    story.append(sp(0.5))

    story.append(colored_box([
        ["<b>The first session should answer:</b> What does 'good' look like from Credit's "
         "lens at login, and how do we surface that to Sales at the point of data capture? "
         "This question, answered well, unlocks the most TAT reduction available in the LAP funnel.", "callout"]
    ], bg=colors.HexColor('#FFF8E1'), border_color=ORANGE, styles=styles, left_accent=ORANGE))

    story.append(sp(0.5))
    story.append(p(
        "Problems H4, H3, and H7 (unified case summary, valuation triangulation, "
        "document automation) are high value and should be sequenced in parallel "
        "where bandwidth allows — but they do not depend on Steps 1–3 being complete first.",
        styles['body_grey']))

    story.append(sp(1))
    story.append(hr(DIVIDER))
    story.append(p(
        "Problem-first document. Solutioning to follow once problems are agreed. "
        "All field observations are from the Delhi branch visit, June 2026. "
        "TAT estimates are directional — actual stage-level data is a recommended next step.",
        styles['body_grey']))

    return story

# ── RUN ────────────────────────────────────────────────────────────────────────
if __name__ == '__main__':
    build_doc()
