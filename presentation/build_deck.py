"""
Generate the Global Sales Analysis Executive Presentation (16:9 widescreen).
Palette: Corporate Teal (#2E6B6E), Dark Slate (#1E293B), Clean Light (#F8FAFC).
"""

import os
import tempfile
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

# --- Paths ---
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SHOTS_DIR = os.path.join(ROOT, "assets", "screenshots")
OUT_PPTX = os.path.join(ROOT, "presentation", "Global_Sales_Executive_Deck.pptx")

# --- Corporate Palette ---
C_TEAL = RGBColor(0x2E, 0x6B, 0x6E)       # #2E6B6E Primary Teal
C_TEAL_DARK = RGBColor(0x1E, 0x4D, 0x50)  # #1E4D50 Deep Teal
C_TEAL_LIGHT = RGBColor(0xE6, 0xF0, 0xF0) # #E6F0F0 Soft Teal Tint
C_SLATE = RGBColor(0x1E, 0x29, 0x3B)      # #1E293B Dark Slate
C_SLATE_MID = RGBColor(0x47, 0x55, 0x69)  # #475569 Body Slate
C_MUTED = RGBColor(0x64, 0x74, 0x8B)      # #64748B Muted Gray
C_BG = RGBColor(0xF8, 0xFA, 0xFC)         # #F8FAFC Clean Light BG
C_WHITE = RGBColor(0xFF, 0xFF, 0xFF)
C_BORDER = RGBColor(0xCB, 0xD5, 0xE1)     # #CBD5E1 Subtle Border
C_GREEN = RGBColor(0x0F, 0x76, 0x6E)
C_AMBER = RGBColor(0xD9, 0x77, 0x06)
C_RED = RGBColor(0xB9, 0x1C, 0x1C)

FONT = "Segoe UI"


def set_slide_bg(slide, color):
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_header(slide, title, subtitle, page_num, total_pages=9):
    # Top accent bar
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.08))
    bar.fill.solid()
    bar.fill.fore_color.rgb = C_TEAL
    bar.line.fill.background()

    # Title
    tb = slide.shapes.add_textbox(Inches(0.6), Inches(0.28), Inches(11.0), Inches(0.55))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
    p = tf.paragraphs[0]
    p.text = title
    p.font.name = FONT
    p.font.size = Pt(24)
    p.font.bold = True
    p.font.color.rgb = C_SLATE

    # Subtitle
    sb = slide.shapes.add_textbox(Inches(0.6), Inches(0.80), Inches(11.5), Inches(0.32))
    stf = sb.text_frame
    stf.word_wrap = True
    stf.margin_left = stf.margin_top = stf.margin_right = stf.margin_bottom = 0
    sp = stf.paragraphs[0]
    sp.text = subtitle
    sp.font.name = FONT
    sp.font.size = Pt(12)
    sp.font.color.rgb = C_MUTED

    # Subtle divider line
    line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.6), Inches(1.18), Inches(12.133), Inches(0.015))
    line.fill.solid()
    line.fill.fore_color.rgb = C_BORDER
    line.line.fill.background()

    # Footer
    ft = slide.shapes.add_textbox(Inches(0.6), Inches(7.12), Inches(9.0), Inches(0.25))
    ftf = ft.text_frame
    ftf.margin_left = ftf.margin_top = 0
    fp = ftf.paragraphs[0]
    fp.text = "Global Sales Analysis  |  Multi-Currency Power BI Executive Review  |  EUR-Normalized (ECB)"
    fp.font.name = FONT
    fp.font.size = Pt(8.5)
    fp.font.color.rgb = C_MUTED

    pg = slide.shapes.add_textbox(Inches(11.8), Inches(7.12), Inches(0.933), Inches(0.25))
    ptf = pg.text_frame
    ptf.margin_right = ptf.margin_top = 0
    pp = ptf.paragraphs[0]
    pp.text = f"{page_num} / {total_pages}"
    pp.alignment = PP_ALIGN.RIGHT
    pp.font.name = FONT
    pp.font.size = Pt(8.5)
    pp.font.bold = True
    pp.font.color.rgb = C_TEAL


def add_card(slide, left, top, width, height, fill_color=C_WHITE, border_color=C_BORDER, accent_left=None):
    card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    card.adjustments[0] = 0.04
    card.fill.solid()
    card.fill.fore_color.rgb = fill_color
    if border_color:
        card.line.color.rgb = border_color
        card.line.width = Pt(0.75)
    else:
        card.line.fill.background()

    if accent_left:
        acc = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top + Inches(0.08), Inches(0.07), height - Inches(0.16))
        acc.fill.solid()
        acc.fill.fore_color.rgb = accent_left
        acc.line.fill.background()
    return card


def add_picture_fitted(slide, img_path, box_left, box_top, box_w, box_h, border=True):
    """Place an image centered inside the bounding box while preserving its exact aspect ratio."""
    with Image.open(img_path) as im:
        iw, ih = im.size
    img_ratio = iw / ih
    box_ratio = box_w / box_h
    if img_ratio > box_ratio:
        w = box_w
        h = box_w / img_ratio
    else:
        h = box_h
        w = box_h * img_ratio
    left = box_left + (box_w - w) / 2
    top = box_top + (box_h - h) / 2
    if border:
        frame = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE,
            Inches(left - 0.04), Inches(top - 0.04), Inches(w + 0.08), Inches(h + 0.08)
        )
        frame.fill.solid()
        frame.fill.fore_color.rgb = C_WHITE
        frame.line.color.rgb = C_BORDER
        frame.line.width = Pt(1.0)
    slide.shapes.add_picture(img_path, Inches(left), Inches(top), width=Inches(w), height=Inches(h))


def add_bullets(slide, left, top, width, height, items, font_size=11.5, space_after=8):
    tb = slide.shapes.add_textbox(left, top, width, height)
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    for idx, (lead, body) in enumerate(items):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.space_after = Pt(space_after)
        r1 = p.add_run()
        r1.text = f"▸ {lead}: " if lead else "▸ "
        r1.font.name = FONT
        r1.font.size = Pt(font_size)
        r1.font.bold = True
        r1.font.color.rgb = C_TEAL_DARK

        r2 = p.add_run()
        r2.text = body
        r2.font.name = FONT
        r2.font.size = Pt(font_size)
        r2.font.color.rgb = C_SLATE_MID


def build_charts(tmpdir):
    paths = {}

    # 1. Annual Revenue Chart (Slide 4)
    fig, ax = plt.subplots(figsize=(6.4, 3.2), dpi=220)
    fig.patch.set_facecolor("#FFFFFF")
    ax.set_facecolor("#FFFFFF")
    years = ["2011", "2012", "2013"]
    rev = [5.83, 5.02, 14.49]
    colors = ["#64748B", "#94A3B8", "#2E6B6E"]
    bars = ax.bar(years, rev, color=colors, width=0.52, zorder=3)
    ax.set_ylim(0, 17.5)
    ax.set_ylabel("Revenue (€ Millions)", fontsize=9.5, color="#475569", fontweight="bold")
    ax.set_title("Full-Year Revenue Trajectory (EUR)", fontsize=11.5, color="#1E293B", fontweight="bold", pad=10)
    ax.grid(axis="y", linestyle="--", alpha=0.45, color="#CBD5E1", zorder=0)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color("#CBD5E1")
    ax.spines["bottom"].set_color("#CBD5E1")
    ax.tick_params(colors="#1E293B", labelsize=9.5)
    labels = ["€5.83M\n(Baseline)", "€5.02M\n(-13.9% YoY)", "€14.49M\n(+188.7% YoY)"]
    for bar, lbl in zip(bars, labels):
        ax.text(
            bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.45, lbl,
            ha="center", va="bottom", fontsize=9, fontweight="bold", color="#1E293B"
        )
    plt.tight_layout()
    p1 = os.path.join(tmpdir, "chart_yoy.png")
    fig.savefig(p1, dpi=220)
    plt.close(fig)
    paths["yoy"] = p1

    # 2. Country Revenue Horizontal Bar Chart (Slide 5)
    fig, ax = plt.subplots(figsize=(6.6, 4.3), dpi=220)
    fig.patch.set_facecolor("#FFFFFF")
    ax.set_facecolor("#FFFFFF")
    countries = ["Canada", "France", "Germany", "United Kingdom", "Australia", "United States"]
    sales = [1.47, 2.37, 2.79, 3.88, 5.89, 9.02]
    aovs = ["AOV €437", "AOV €976", "AOV €1,123", "AOV €1,279", "AOV €876", "AOV €943"]
    bar_colors = ["#94A3B8", "#64748B", "#475569", "#2E6B6E", "#2E6B6E", "#1E4D50"]
    y_pos = np.arange(len(countries))
    bars = ax.barh(y_pos, sales, color=bar_colors, height=0.58, zorder=3)
    ax.set_yticks(y_pos)
    ax.set_yticklabels(countries, fontsize=10, fontweight="bold", color="#1E293B")
    ax.set_xlim(0, 11.8)
    ax.set_xlabel("Revenue (€ Millions, EUR-Normalized)", fontsize=9.5, color="#475569", fontweight="bold")
    ax.set_title("Revenue & Average Order Value by Country", fontsize=11.5, color="#1E293B", fontweight="bold", pad=10)
    ax.grid(axis="x", linestyle="--", alpha=0.45, color="#CBD5E1", zorder=0)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color("#CBD5E1")
    ax.spines["bottom"].set_color("#CBD5E1")
    for bar, s, aov in zip(bars, sales, aovs):
        ax.text(
            bar.get_width() + 0.18, bar.get_y() + bar.get_height() / 2,
            f"€{s:.2f}M  ({aov})", va="center", ha="left", fontsize=8.8, fontweight="bold", color="#1E293B"
        )
    plt.tight_layout()
    p2 = os.path.join(tmpdir, "chart_country.png")
    fig.savefig(p2, dpi=220)
    plt.close(fig)
    paths["country"] = p2

    # 3. Color Revenue vs. Unit Share Paradox Chart (Slide 7)
    fig, ax = plt.subplots(figsize=(6.4, 4.2), dpi=220)
    fig.patch.set_facecolor("#FFFFFF")
    ax.set_facecolor("#FFFFFF")
    cols = ["Black", "Red", "Silver", "Yellow", "Blue", "NA (Acc.)"]
    rev_pct = [30.1, 25.4, 17.7, 16.9, 8.0, 1.5]
    unit_pct = [16.3, 8.1, 5.7, 8.0, 6.6, 47.9]
    x = np.arange(len(cols))
    w = 0.36
    b1 = ax.bar(x - w / 2, rev_pct, width=w, label="% of Revenue (€)", color="#2E6B6E", zorder=3)
    b2 = ax.bar(x + w / 2, unit_pct, width=w, label="% of Units Sold", color="#94A3B8", zorder=3)
    ax.set_xticks(x)
    ax.set_xticklabels(cols, fontsize=9.2, fontweight="bold", color="#1E293B")
    ax.set_ylim(0, 56)
    ax.set_ylabel("Share of Total (%)", fontsize=9.5, color="#475569", fontweight="bold")
    ax.set_title("The Volume-vs-Value Paradox by Product Color", fontsize=11, color="#1E293B", fontweight="bold", pad=10)
    ax.legend(frameon=False, fontsize=9, loc="upper left")
    ax.grid(axis="y", linestyle="--", alpha=0.45, color="#CBD5E1", zorder=0)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    for bars_grp in (b1, b2):
        for bar in bars_grp:
            h = bar.get_height()
            ax.text(
                bar.get_x() + bar.get_width() / 2, h + 0.8, f"{h:.1f}%",
                ha="center", va="bottom", fontsize=7.8, fontweight="bold", color="#1E293B"
            )
    plt.tight_layout()
    p3 = os.path.join(tmpdir, "chart_color.png")
    fig.savefig(p3, dpi=220)
    plt.close(fig)
    paths["color"] = p3

    return paths


def main():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank = prs.slide_layouts[6]

    with tempfile.TemporaryDirectory() as tmpdir:
        charts = build_charts(tmpdir)

        # =====================================================================
        # SLIDE 1: TITLE & EXECUTIVE CONTEXT
        # =====================================================================
        s1 = prs.slides.add_slide(blank)
        set_slide_bg(s1, C_SLATE)

        # Left vertical teal accent panel
        panel = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(0.45), Inches(7.5))
        panel.fill.solid()
        panel.fill.fore_color.rgb = C_TEAL
        panel.line.fill.background()

        # Decorative teal accent stripe
        stripe = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(1.0), Inches(1.35), Inches(1.3), Inches(0.07))
        stripe.fill.solid()
        stripe.fill.fore_color.rgb = C_TEAL
        stripe.line.fill.background()

        # Eyebrow
        eb = s1.shapes.add_textbox(Inches(1.0), Inches(1.55), Inches(10.5), Inches(0.4))
        p = eb.text_frame.paragraphs[0]
        p.text = "BUSINESS INTELLIGENCE  •  POWER BI EXECUTIVE PORTFOLIO"
        p.font.name = FONT
        p.font.size = Pt(11.5)
        p.font.bold = True
        p.font.color.rgb = RGBColor(0x7F, 0xC8, 0xCA)

        # Main Title
        mt = s1.shapes.add_textbox(Inches(1.0), Inches(2.05), Inches(11.2), Inches(1.2))
        mt.text_frame.word_wrap = True
        p = mt.text_frame.paragraphs[0]
        p.text = "Global Sales Analysis"
        p.font.name = FONT
        p.font.size = Pt(46)
        p.font.bold = True
        p.font.color.rgb = C_WHITE

        # Subtitle
        sub = s1.shapes.add_textbox(Inches(1.0), Inches(3.2), Inches(10.8), Inches(0.9))
        sub.text_frame.word_wrap = True
        p = sub.text_frame.paragraphs[0]
        p.text = (
            "Multi-Currency Commercial Performance, Live ECB FX Modeling & Regional Governance\n"
            "Reporting Horizon: Dec 2010 – Jan 2014  |  6 Markets  |  EUR-Normalized Semantic Model"
        )
        p.font.name = FONT
        p.font.size = Pt(16)
        p.font.color.rgb = RGBColor(0xCB, 0xD5, 0xE1)

        # Bottom executive stat strip (4 dark teal cards)
        stats = [
            ("€25.41M", "Total Revenue (EUR)"),
            ("60,339", "Units Sold / 27.6K Orders"),
            ("41.19%", "Blended Gross Margin"),
            ("6 Markets", "Dynamic FX & RLS Roles"),
        ]
        for i, (val, lbl) in enumerate(stats):
            x = Inches(1.0 + i * 2.95)
            card = add_card(s1, x, Inches(5.15), Inches(2.7), Inches(1.35), fill_color=C_TEAL_DARK, border_color=C_TEAL)
            tb = s1.shapes.add_textbox(x + Inches(0.2), Inches(5.32), Inches(2.3), Inches(1.0))
            tf = tb.text_frame
            tf.word_wrap = True
            p1 = tf.paragraphs[0]
            p1.text = val
            p1.font.name = FONT
            p1.font.size = Pt(26)
            p1.font.bold = True
            p1.font.color.rgb = C_WHITE
            p2 = tf.add_paragraph()
            p2.text = lbl
            p2.font.name = FONT
            p2.font.size = Pt(10.5)
            p2.font.color.rgb = RGBColor(0xCB, 0xE5, 0xE6)

        # =====================================================================
        # SLIDE 2: BUSINESS OBJECTIVES & SOLUTION SCOPE
        # =====================================================================
        s2 = prs.slides.add_slide(blank)
        set_slide_bg(s2, C_BG)
        add_header(s2, "Business Objectives & Executive Solution Scope",
                   "Unifying fragmented multi-currency sales data into a governed, interactive Power BI decision platform", 2)

        cards_s2 = [
            ("1. Eliminate Multi-Currency Distortion",
             "Transactions across USD, AUD, GBP, CAD, and DEM prevented apples-to-apples leadership comparisons. Automated live ECB spot-rate normalization into EUR with on-the-fly currency switching."),
            ("2. Expose Volume vs. Margin Drivers",
             "High-velocity accessories masked true profit generators. Built color, SKU, and product-line profitability diagnostics to guide inventory and bundling strategy."),
            ("3. Enforce Regional Data Governance",
             "Country leads require isolated territory visibility. Engineered 6 static Row-Level Security (RLS) roles alongside an RLS-free public portfolio build."),
        ]
        for i, (h, desc) in enumerate(cards_s2):
            y = Inches(1.48 + i * 1.8)
            add_card(s2, Inches(0.6), y, Inches(5.45), Inches(1.58), accent_left=C_TEAL)
            tb = s2.shapes.add_textbox(Inches(0.85), y + Inches(0.14), Inches(5.05), Inches(1.32))
            tf = tb.text_frame
            tf.word_wrap = True
            p1 = tf.paragraphs[0]
            p1.text = h
            p1.font.name = FONT
            p1.font.size = Pt(13)
            p1.font.bold = True
            p1.font.color.rgb = C_SLATE
            p2 = tf.add_paragraph()
            p2.space_before = Pt(4)
            p2.text = desc
            p2.font.name = FONT
            p2.font.size = Pt(10.5)
            p2.font.color.rgb = C_SLATE_MID

        # Right side: Overview screenshot
        add_picture_fitted(s2, os.path.join(SHOTS_DIR, "2.png"), 6.35, 1.48, 6.38, 4.95)
        cap = s2.shapes.add_textbox(Inches(6.35), Inches(6.52), Inches(6.38), Inches(0.35))
        cp = cap.text_frame.paragraphs[0]
        cp.text = "Live Power BI Overview: 6-currency slicer, country map, color matrix & unit distribution"
        cp.alignment = PP_ALIGN.CENTER
        cp.font.name = FONT
        cp.font.size = Pt(9.5)
        cp.font.italic = True
        cp.font.color.rgb = C_MUTED

        # =====================================================================
        # SLIDE 3: DATA ARCHITECTURE, MULTI-CURRENCY & RLS DESIGN
        # =====================================================================
        s3 = prs.slides.add_slide(blank)
        set_slide_bg(s3, C_BG)
        add_header(s3, "Data Architecture: Star Schema, Dynamic FX & RLS",
                   "Version-controlled PBIP / TMDL semantic model engineered for scalability, precision, and governance", 3)

        # Left: Data Model screenshot
        add_picture_fitted(s3, os.path.join(SHOTS_DIR, "4.png"), 0.6, 1.48, 6.65, 5.15)

        # Right: 3 architecture pillars
        arch = [
            ("Star Schema & Tabular Engineering",
             "factInternetSales (60,339 active rows) linked to dimCustomer, dimProduct, dimSalesTerritory, Calender Table, and Exchange Rates. Includes 27 explicit DAX measures & a Time Intelligence Calculation Group (YTD, MTD, PY, YoY)."),
            ("Dynamic Multi-Currency FX Pipeline",
             "Power Query unpivots 6 currency columns, filters 59 NULL rows, and scrapes live Euro spot rates from ecb.europa.eu. Disconnected dimCurrency drives dynamic display conversion via DAX TREATAS."),
            ("Row-Level Security (6 Country Roles)",
             "Static RLS roles filter dimSalesTerritory[SalesTerritoryCountry] for Australia, Canada, France, Germany, UK, and US. Public demo uses an RLS-free build for Publish to Web compliance."),
        ]
        for i, (h, desc) in enumerate(arch):
            y = Inches(1.48 + i * 1.78)
            add_card(s3, Inches(7.5), y, Inches(5.23), Inches(1.58), accent_left=C_TEAL_DARK)
            tb = s3.shapes.add_textbox(Inches(7.72), y + Inches(0.12), Inches(4.88), Inches(1.35))
            tf = tb.text_frame
            tf.word_wrap = True
            p1 = tf.paragraphs[0]
            p1.text = h
            p1.font.name = FONT
            p1.font.size = Pt(12.5)
            p1.font.bold = True
            p1.font.color.rgb = C_SLATE
            p2 = tf.add_paragraph()
            p2.space_before = Pt(4)
            p2.text = desc
            p2.font.name = FONT
            p2.font.size = Pt(10)
            p2.font.color.rgb = C_SLATE_MID

        # =====================================================================
        # SLIDE 4: EXECUTIVE KPI OVERVIEW & YOY TRAJECTORY
        # =====================================================================
        s4 = prs.slides.add_slide(blank)
        set_slide_bg(s4, C_BG)
        add_header(s4, "Executive KPI Overview & YoY Revenue Trajectory",
                   "Verified multi-currency performance normalized to EUR (29 Dec 2010 – 28 Jan 2014)", 4)

        kpis = [
            ("€25.41M", "Total Revenue (EUR)", "€25,409,876 across 6 markets", C_TEAL),
            ("41.19%", "Gross Margin (€10.47M)", "Led by Mountain line (45.87%)", C_GREEN),
            ("60,339", "Total Units Sold", "27,600 orders | €920.65 AOV", C_SLATE),
            ("99.995%", "On-Time Fulfillment", "Only 3 late orders (€7,952)", C_TEAL_DARK),
        ]
        for i, (val, title, sub_t, acc) in enumerate(kpis):
            x = Inches(0.6 + i * 3.1)
            add_card(s4, x, Inches(1.45), Inches(2.85), Inches(1.38), accent_left=acc)
            tb = s4.shapes.add_textbox(x + Inches(0.2), Inches(1.55), Inches(2.55), Inches(1.2))
            tf = tb.text_frame
            tf.word_wrap = True
            p1 = tf.paragraphs[0]
            p1.text = val
            p1.font.name = FONT
            p1.font.size = Pt(26)
            p1.font.bold = True
            p1.font.color.rgb = acc
            p2 = tf.add_paragraph()
            p2.text = title
            p2.font.name = FONT
            p2.font.size = Pt(11)
            p2.font.bold = True
            p2.font.color.rgb = C_SLATE
            p3 = tf.add_paragraph()
            p3.text = sub_t
            p3.font.name = FONT
            p3.font.size = Pt(9.2)
            p3.font.color.rgb = C_MUTED

        # Chart bottom-left
        add_picture_fitted(s4, charts["yoy"], 0.6, 3.05, 6.85, 3.85)

        # Insights bottom-right
        add_card(s4, Inches(7.7), Inches(3.05), Inches(5.03), Inches(3.85), fill_color=C_WHITE)
        hdr = s4.shapes.add_textbox(Inches(7.95), Inches(3.22), Inches(4.5), Inches(0.4))
        hp = hdr.text_frame.paragraphs[0]
        hp.text = "Key Performance Takeaways"
        hp.font.name = FONT
        hp.font.size = Pt(14)
        hp.font.bold = True
        hp.font.color.rgb = C_TEAL_DARK

        add_bullets(s4, Inches(7.95), Inches(3.72), Inches(4.55), Inches(3.0), [
            ("2013 Breakout (+188.7% YoY)", "Revenue surged to €14.49M (57% of cumulative total) as order volume jumped 6.5x to 21,289 orders."),
            ("Strong Q4 Seasonality", "2013 monthly sales climbed from €694K (Feb) to a peak of €1.67M in December (5,520 units)."),
            ("2012 Mix Shift", "Revenue dipped -13.9% in 2012 despite +57.4% unit growth due to lower-priced bike introductions, while margin rose +133 bps."),
            ("Partial Jan 2014 Context", "Jan 2014 contains 28 days of accessories-only orders (€43.9K, 55.9% margin), explaining the unfiltered 0.17% YoY card."),
        ], font_size=10.5, space_after=9)

        # =====================================================================
        # SLIDE 5: REGIONAL & COUNTRY PERFORMANCE
        # =====================================================================
        s5 = prs.slides.add_slide(blank)
        set_slide_bg(s5, C_BG)
        add_header(s5, "Regional & Country Performance Breakdown",
                   "North America leads volume (41.3%), while Europe (UK & Germany) commands the highest Average Order Values", 5)

        add_picture_fitted(s5, charts["country"], 0.6, 1.45, 7.0, 5.35)

        reg_cards = [
            ("North America — €10.49M (41.3%)",
             "US (€9.02M, #1) grew +280% in 2013, but 99.77% of US revenue comes solely from Southwest (€5.49M) & Northwest (€3.51M). East & Central US total < €21K.",
             C_TEAL_DARK),
            ("Europe — €9.03M (35.5%)",
             "Highest basket economics globally: UK (€1,279 AOV), Germany (€1,123 AOV), and France (€976 AOV). Strong premium bike demand across DACH & UK.",
             C_TEAL),
            ("Pacific (Australia) — €5.89M (23.2%)",
             "#2 country globally with 13,345 units and the highest customer lifetime value (€1,639 revenue & 1.87 orders per active customer).",
             C_GREEN),
        ]
        for i, (h, desc, acc) in enumerate(reg_cards):
            y = Inches(1.45 + i * 1.82)
            add_card(s5, Inches(7.85), y, Inches(4.88), Inches(1.62), accent_left=acc)
            tb = s5.shapes.add_textbox(Inches(8.08), y + Inches(0.14), Inches(4.52), Inches(1.38))
            tf = tb.text_frame
            tf.word_wrap = True
            p1 = tf.paragraphs[0]
            p1.text = h
            p1.font.name = FONT
            p1.font.size = Pt(12.5)
            p1.font.bold = True
            p1.font.color.rgb = C_SLATE
            p2 = tf.add_paragraph()
            p2.space_before = Pt(5)
            p2.text = desc
            p2.font.name = FONT
            p2.font.size = Pt(10.2)
            p2.font.color.rgb = C_SLATE_MID

        # =====================================================================
        # SLIDE 6: INTERACTIVE COUNTRY DRILL-DOWN (CANADA SPOTLIGHT)
        # =====================================================================
        s6 = prs.slides.add_slide(blank)
        set_slide_bg(s6, C_BG)
        add_header(s6, "Interactive Tooltip Drill-Down: Canada Market Spotlight",
                   "Custom Power BI report-page tooltips surface live target attainment, revenue, and YoY trajectory on hover", 6)

        add_picture_fitted(s6, os.path.join(SHOTS_DIR, "1.jpg"), 0.6, 1.48, 7.75, 5.25)

        add_card(s6, Inches(8.6), Inches(1.48), Inches(4.13), Inches(5.25), accent_left=C_AMBER)
        tb = s6.shapes.add_textbox(Inches(8.85), Inches(1.65), Inches(3.72), Inches(0.45))
        p = tb.text_frame.paragraphs[0]
        p.text = "Canada Commercial Diagnosis"
        p.font.name = FONT
        p.font.size = Pt(14)
        p.font.bold = True
        p.font.color.rgb = C_SLATE

        add_bullets(s6, Inches(8.85), Inches(2.2), Inches(3.72), Inches(4.3), [
            ("High Volume, Low Value", "7,620 units (#3 globally) across 3,375 orders, yet only €1.47M revenue (5.8% share)."),
            ("53% Below Global AOV", "Canada AOV is €436.66 vs. €920.65 global average—and less than 40% of UK/Germany AOV."),
            ("Strongest Country Margin", "41.91% gross margin reflects heavy accessory mix rather than flagship bike conversions."),
            ("Actionable Upside", "Bundling accessories with Mountain-200 / Road-250 bikes can lift Canada AOV toward €700+."),
        ], font_size=10.8, space_after=12)

        # =====================================================================
        # SLIDE 7: PRODUCT, COLOR & CATEGORY PROFITABILITY
        # =====================================================================
        s7 = prs.slides.add_slide(blank)
        set_slide_bg(s7, C_BG)
        add_header(s7, "Product, Color & Category Profitability",
                   "Top 3 bike colors drive 73.2% of revenue, while uncolored accessories generate 47.9% of unit volume at 62.6% margin", 7)

        add_picture_fitted(s7, charts["color"], 0.6, 1.48, 6.7, 5.25)

        # Right: Top Product Models summary table card
        add_card(s7, Inches(7.55), Inches(1.48), Inches(5.18), Inches(3.55))
        t_hdr = s7.shapes.add_textbox(Inches(7.78), Inches(1.62), Inches(4.7), Inches(0.38))
        tp = t_hdr.text_frame.paragraphs[0]
        tp.text = "Top 5 Product Models by Revenue (EUR)"
        tp.font.name = FONT
        tp.font.size = Pt(13)
        tp.font.bold = True
        tp.font.color.rgb = C_TEAL_DARK

        rows_data = [
            ["Model", "Revenue", "Share", "Margin"],
            ["Mountain-200", "€7.03M", "27.7%", "45.6%"],
            ["Road-150", "€4.61M", "18.1%", "39.3%"],
            ["Road-250", "€3.77M", "14.8%", "37.9%"],
            ["Touring-1000", "€2.65M", "10.4%", "37.8%"],
            ["Road-350-W", "€1.40M", "5.5%", "36.4%"],
        ]
        tbl_shape = s7.shapes.add_table(6, 4, Inches(7.78), Inches(2.08), Inches(4.72), Inches(2.7))
        tbl = tbl_shape.table
        col_widths = [Inches(1.68), Inches(1.08), Inches(0.96), Inches(1.0)]
        for ci, cw in enumerate(col_widths):
            tbl.columns[ci].width = cw
        for ri, row in enumerate(rows_data):
            for ci, val in enumerate(row):
                cell = tbl.cell(ri, ci)
                cell.vertical_anchor = MSO_ANCHOR.MIDDLE
                cell.fill.solid()
                if ri == 0:
                    cell.fill.fore_color.rgb = C_TEAL
                elif ri % 2 == 1:
                    cell.fill.fore_color.rgb = C_TEAL_LIGHT
                else:
                    cell.fill.fore_color.rgb = C_WHITE
                p = cell.text_frame.paragraphs[0]
                p.text = val
                p.alignment = PP_ALIGN.LEFT if ci == 0 else PP_ALIGN.RIGHT
                p.font.name = FONT
                p.font.size = Pt(10)
                p.font.bold = (ri == 0 or ri == 1)
                p.font.color.rgb = C_WHITE if ri == 0 else C_SLATE

        # Bottom-right highlight callout
        add_card(s7, Inches(7.55), Inches(5.22), Inches(5.18), Inches(1.51), fill_color=C_TEAL_LIGHT, border_color=C_TEAL)
        cb = s7.shapes.add_textbox(Inches(7.78), Inches(5.35), Inches(4.75), Inches(1.25))
        ctf = cb.text_frame
        ctf.word_wrap = True
        p1 = ctf.paragraphs[0]
        p1.text = "Profitability Spotlight: Mountain vs. Road"
        p1.font.name = FONT
        p1.font.size = Pt(11.5)
        p1.font.bold = True
        p1.font.color.rgb = C_TEAL_DARK
        p2 = ctf.add_paragraph()
        p2.space_before = Pt(4)
        p2.text = (
            "Road bikes lead top-line sales (€12.45M / 49.0%), but Mountain bikes deliver "
            "+757 bps higher gross margin (45.87% vs. 38.30%). Top SKU: Mountain-200 Black, 46 (€1.22M)."
        )
        p2.font.name = FONT
        p2.font.size = Pt(10)
        p2.font.color.rgb = C_SLATE

        # =====================================================================
        # SLIDE 8: TOP SELLING PRODUCTS & DEMAND VELOCITY
        # =====================================================================
        s8 = prs.slides.add_slide(blank)
        set_slide_bg(s8, C_BG)
        add_header(s8, "Top Selling Products & Daily Demand Velocity",
                   "SKU-level catalog performance highlights high-frequency accessory leaders and long-tail rationalization potential", 8)

        add_picture_fitted(s8, os.path.join(SHOTS_DIR, "3.png"), 0.6, 1.48, 7.65, 5.25)

        add_card(s8, Inches(8.5), Inches(1.48), Inches(4.23), Inches(5.25), accent_left=C_TEAL)
        tb = s8.shapes.add_textbox(Inches(8.74), Inches(1.65), Inches(3.8), Inches(0.45))
        p = tb.text_frame.paragraphs[0]
        p.text = "Catalog & Velocity Insights"
        p.font.name = FONT
        p.font.size = Pt(14)
        p.font.bold = True
        p.font.color.rgb = C_SLATE

        add_bullets(s8, Inches(8.74), Inches(2.2), Inches(3.8), Inches(4.3), [
            ("Top Volume Drivers", "Water Bottle - 30 oz. (4,244 units), Patch Kit (3,191), and Mountain Tire Tube (3,095) lead unit demand at 62.6% margin."),
            ("26.1% Catalog Utilization", "Only 158 of 606 dimProduct SKUs generated sales—indicating 448 inactive/legacy SKUs ripe for pruning."),
            ("Balanced Customer Base", "Revenue is evenly split across Female (50.3%) and Male (49.7%) buyers; Married customers contribute 52.5%."),
            ("Low-Margin Apparel Drag", "Multi-color items (e.g., AWC Logo Cap, 2,190 units) run at just 23.0% margin—use selectively as promo giveaways."),
        ], font_size=10.6, space_after=11)

        # =====================================================================
        # SLIDE 9: KEY RISKS, OPPORTUNITIES & STRATEGIC ROADMAP
        # =====================================================================
        s9 = prs.slides.add_slide(blank)
        set_slide_bg(s9, C_BG)
        add_header(s9, "Key Risks, Opportunities & Strategic Roadmap",
                   "Prioritized commercial and BI governance actions to capture untapped growth and protect margins", 9)

        # Left column: Key Risks
        add_card(s9, Inches(0.6), Inches(1.48), Inches(5.65), Inches(5.32), accent_left=C_RED)
        rh = s9.shapes.add_textbox(Inches(0.85), Inches(1.65), Inches(5.2), Inches(0.4))
        rp = rh.text_frame.paragraphs[0]
        rp.text = "Structural Risks & Governance Flags"
        rp.font.name = FONT
        rp.font.size = Pt(14.5)
        rp.font.bold = True
        rp.font.color.rgb = C_RED

        add_bullets(s9, Inches(0.85), Inches(2.2), Inches(5.2), Inches(4.4), [
            ("US Geographic Concentration", "99.77% of US revenue relies on Southwest & Northwest; East Coast & Central US contribute < 0.1%."),
            ("USD FX Exposure (55.5%)", "€14.11M of EUR-normalized sales originate in USD, creating earnings sensitivity to EUR/USD swings."),
            ("Single-Model Concentration", "Mountain-200 alone drives 27.7% of company revenue (€7.03M)—supply chain disruptions pose outsized risk."),
            ("Legacy DEM FX Governance", "76 German transactions booked in DEM (€237.8K) default to rate 1.0 in ECB lookup vs. the official 1.95583 DEM/EUR fixed peg."),
        ], font_size=11, space_after=13)

        # Right column: Prioritized Recommendations
        add_card(s9, Inches(6.55), Inches(1.48), Inches(6.18), Inches(5.32), accent_left=C_GREEN)
        oh = s9.shapes.add_textbox(Inches(6.8), Inches(1.65), Inches(5.7), Inches(0.4))
        op = oh.text_frame.paragraphs[0]
        op.text = "Prioritized Strategic Roadmap (Next 2 Quarters)"
        op.font.name = FONT
        op.font.size = Pt(14.5)
        op.font.bold = True
        op.font.color.rgb = C_GREEN

        recs = [
            ("P1 — Expand US East & Central Territories",
             "Audit logistics SLAs and launch geo-targeted acquisition in Southeast, Northeast & Central US to unlock +€2–4M incremental demand."),
            ("P2 — Canada Bike + Accessory Bundling",
             "Pair high-margin accessories (62.6% margin) with Mountain-200 & Road-250 bikes to lift Canada AOV from €437 toward €700+."),
            ("P3 — Prioritize DACH/UK Mountain-200 Stock",
             "Front-load Mountain-200 (45.6% margin) & Silver/Black inventory ahead of Q4 peak (Dec €1.67M), targeting €1,100+ AOV markets."),
            ("P4 — Upgrade FX & Semantic Governance",
             "Move from static spot rates to a daily historical FX table, apply the official 1.95583 DEM peg, and prune 448 inactive catalog SKUs."),
        ]
        for idx, (title, body) in enumerate(recs):
            y = Inches(2.2 + idx * 1.12)
            tb = s9.shapes.add_textbox(Inches(6.8), y, Inches(5.72), Inches(1.02))
            tf = tb.text_frame
            tf.word_wrap = True
            p1 = tf.paragraphs[0]
            p1.text = title
            p1.font.name = FONT
            p1.font.size = Pt(11.5)
            p1.font.bold = True
            p1.font.color.rgb = C_TEAL_DARK
            p2 = tf.add_paragraph()
            p2.space_before = Pt(2)
            p2.text = body
            p2.font.name = FONT
            p2.font.size = Pt(10)
            p2.font.color.rgb = C_SLATE_MID

        prs.save(OUT_PPTX)
        print(f"Successfully generated: {OUT_PPTX} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    main()
