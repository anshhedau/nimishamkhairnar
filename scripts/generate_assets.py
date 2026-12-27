#!/usr/bin/env python3
"""
Reusable Apple-inspired Light & Dark SVG generator for Nimisha Khairnar's
GitHub Profile README.

To add a new project or MSc/hackathon card later:
  1. Add an entry to PROJECTS below (see HOW_TO_UPDATE.md).
  2. Run: python3 scripts/generate_assets.py
  3. Reference the new SVG in README.md and git commit + push.
"""

import html
import math
import shutil
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "readme-assets"

FONT_DISPLAY = "-apple-system, 'SF Pro Display', 'Helvetica Neue', 'Inter', Helvetica, Arial, sans-serif"
FONT_TEXT = "-apple-system, 'SF Pro Text', 'Helvetica Neue', 'Inter', Helvetica, Arial, sans-serif"
FONT_MONO = "'SF Mono', ui-monospace, Menlo, Monaco, Consolas, monospace"

THEMES = {
    "light": {
        "surface": "#f5f5f7",
        "panel": "#ffffff",
        "row": "#f5f5f7",
        "row_active": "#fbf1f2",
        "tile": "#ffffff",
        "track": "#e6e6eb",
        "disc": "#f8eaec",
        "ink": "#1d1d1f",
        "ink_secondary": "#515154",
        "ink_tertiary": "#86868b",
        "rule": "#d2d2d7",
        "rule_soft": "#e5e5ea",
        "accent": "#b01c2e",
        "btn_bg": "#b01c2e",
        "demand": "#2563eb",
        "supply": "#ea580c",
        "clear": "#d97706",
        "series": ["#b01c2e", "#cf4455", "#6e6e73", "#aeaeb2"],
    },
    "dark": {
        "surface": "#161617",
        "panel": "#1c1c1e",
        "row": "#232326",
        "row_active": "#2c171a",
        "tile": "#1f1f22",
        "track": "#27272b",
        "disc": "#2e191d",
        "ink": "#f5f5f7",
        "ink_secondary": "#c7c7cc",
        "ink_tertiary": "#8e8e93",
        "rule": "#2e2e32",
        "rule_soft": "#26262a",
        "accent": "#ff6374",
        "btn_bg": "#c82337",
        "demand": "#7097ff",
        "supply": "#ff7a4d",
        "clear": "#ffe45c",
        "series": ["#ff6374", "#d94f5f", "#8e8e93", "#5c5c60"],
    },
}


def esc(text: str) -> str:
    return html.escape(text, quote=True)


def save_svg(filename: str, content: str) -> None:
    cleaned = content.strip() + "\n"
    ET.fromstring(cleaned)
    (OUT_DIR / filename).write_text(cleaned, encoding="utf-8")


# ---------------------------------------------------------------------------
# 1. HERO (900 x 288)
# ---------------------------------------------------------------------------
def hero_svg(t: dict) -> str:
    layers = [
        ("Fintech", "Double Auction · MSc", True),
        ("AI & Data", "CNNs · NLP · Keras", False),
        ("Analytics", "Python · ETL · SQL", False),
        ("Systems", "Linux · ESP-32 · C", False),
    ]
    rows = []
    for i, (name, tech, active) in enumerate(layers):
        ry = 70 + i * 47
        bg = t["row_active"] if active else t["row"]
        stroke = t["accent"] if active else t["rule_soft"]
        sw = "1.2" if active else "1"
        dot = t["accent"] if active else t["ink_tertiary"]
        title_col = t["accent"] if active else t["ink"]
        conn = (
            f'<line x1="716" y1="{ry + 38}" x2="716" y2="{ry + 47}" stroke="{t["rule"]}" stroke-width="1.2"/>'
            if i < len(layers) - 1 else ""
        )
        rows.append(
            f'<rect x="580" y="{ry}" width="268" height="38" rx="10" fill="{bg}" stroke="{stroke}" stroke-width="{sw}"/>'
            f'<circle cx="596" cy="{ry + 19}" r="3.4" fill="{dot}"/>'
            f'<text x="608" y="{ry + 23}" font-family="{FONT_TEXT}" font-size="11.8" font-weight="600" fill="{title_col}">{esc(name)}</text>'
            f'<text x="836" y="{ry + 22.5}" text-anchor="end" font-family="{FONT_MONO}" font-size="8.6" fill="{t["ink_tertiary"]}">{esc(tech)}</text>'
            f'{conn}'
        )

    kpis = [
        ("90%+", "Accuracy & Gain", 36),
        ("12+", "Projects Built", 168),
        ("10.0", "8th Sem CGPA", 294),
        ("3K+", "Event Reach", 418),
    ]
    kpi_xml = []
    for idx, (val, lbl, x) in enumerate(kpis):
        kpi_xml.append(
            f'<text x="{x}" y="238" font-family="{FONT_DISPLAY}" font-size="22" font-weight="700" fill="{t["ink"]}" letter-spacing="-0.5">{val}</text>'
            f'<text x="{x}" y="255" font-family="{FONT_TEXT}" font-size="11" fill="{t["ink_tertiary"]}">{esc(lbl)}</text>'
        )
        if idx < len(kpis) - 1:
            sep_x = x + (108 if idx in (0, 2) else 102)
            kpi_xml.append(f'<line x1="{sep_x}" y1="220" x2="{sep_x}" y2="255" stroke="{t["rule_soft"]}" stroke-width="1"/>')

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="900" height="288" viewBox="0 0 900 288" role="img" aria-label="Nimisha Khairnar — MSc Fintech with Data Science, AI/ML, Data Analytics">
  <rect x="0.75" y="0.75" width="898.5" height="286.5" rx="22" fill="{t['surface']}" stroke="{t['rule']}" stroke-width="1"/>

  <text x="36" y="50" font-family="{FONT_MONO}" font-size="10.8" font-weight="600" fill="{t['ink_tertiary']}" letter-spacing="1.4">UNIVERSITY OF BRISTOL  ·  MSC FINTECH · 2027</text>

  <text x="34" y="106" font-family="{FONT_DISPLAY}" font-size="48" font-weight="700" fill="{t['ink']}" letter-spacing="-1.6">Nimisha Khairnar</text>
  <text x="36" y="138" font-family="{FONT_DISPLAY}" font-size="18.5" font-weight="600" fill="{t['ink_tertiary']}" letter-spacing="-0.35">Fintech  ·  Data Science  ·  AI &amp; Machine Learning</text>

  <text x="36" y="172" font-family="{FONT_TEXT}" font-size="13.8" fill="{t['ink_secondary']}">MSc Fintech with Data Science candidate at the University of Bristol,</text>
  <text x="36" y="192" font-family="{FONT_TEXT}" font-size="13.8" fill="{t['ink_secondary']}">building market platforms, ML models, ETL pipelines, and IoT prototypes.</text>

  <line x1="36" y1="210" x2="528" y2="210" stroke="{t['rule_soft']}" stroke-width="1"/>
  {''.join(kpi_xml)}

  <rect x="562" y="28" width="302" height="232" rx="18" fill="{t['panel']}" stroke="{t['rule']}" stroke-width="1"/>
  <text x="582" y="54" font-family="{FONT_MONO}" font-size="9.8" font-weight="600" fill="{t['ink_tertiary']}" letter-spacing="1.2">FOCUS STACK</text>
  <text x="846" y="54" text-anchor="end" font-family="{FONT_MONO}" font-size="9.5" fill="{t['accent']}">4 PILLARS</text>
  {''.join(rows)}
</svg>"""


# ---------------------------------------------------------------------------
# 2. FLAGSHIP SPOTLIGHT — DOUBLE AUCTION (900 x 272)
#    https://nimisha-auction.vercel.app
# ---------------------------------------------------------------------------
def spotlight_auction_svg(t: dict) -> str:
    # Step chart mirroring the real Double Auction app's demand/supply ladder
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="900" height="272" viewBox="0 0 900 272" role="img" aria-label="Featured Project: Double Auction — Live sealed-bid trading market">
  <rect x="0.75" y="0.75" width="898.5" height="270.5" rx="22" fill="{t['surface']}" stroke="{t['accent']}" stroke-opacity="0.55" stroke-width="1.3"/>

  <!-- Left accent vertical bar inside margin -->
  <rect x="36" y="34" width="128" height="22" rx="11" fill="{t['disc']}" stroke="{t['accent']}" stroke-opacity="0.45" stroke-width="1"/>
  <circle cx="49" cy="45" r="3.2" fill="{t['accent']}"/>
  <text x="60" y="48.5" font-family="{FONT_MONO}" font-size="9.2" font-weight="700" fill="{t['accent']}" letter-spacing="0.8">FLAGSHIP · LIVE</text>

  <text x="176" y="49" font-family="{FONT_MONO}" font-size="10" font-weight="600" fill="{t['ink_tertiary']}" letter-spacing="0.9">FINTECH · MARKET MICROSTRUCTURE</text>

  <text x="36" y="96" font-family="{FONT_DISPLAY}" font-size="36" font-weight="700" fill="{t['ink']}" letter-spacing="-1.0">Double Auction</text>

  <text x="36" y="128" font-family="{FONT_TEXT}" font-size="14" fill="{t['ink_secondary']}">A live sealed-bid double auction trading app built for a room of traders.</text>
  <text x="36" y="149" font-family="{FONT_TEXT}" font-size="14" fill="{t['ink_secondary']}">Participants submit buy or sell orders at a rupee price across 5-minute</text>
  <text x="36" y="170" font-family="{FONT_TEXT}" font-size="14" fill="{t['ink_secondary']}">rounds; when the book closes, every trade clears at one uniform price.</text>

  <!-- Subtle feature chips -->
  <g font-family="{FONT_MONO}" font-size="10" font-weight="600">
    <rect x="36" y="192" width="96" height="24" rx="7" fill="{t['panel']}" stroke="{t['rule']}" stroke-width="1"/>
    <text x="84" y="207.5" text-anchor="middle" fill="{t['ink_secondary']}">Order Book</text>

    <rect x="140" y="192" width="106" height="24" rx="7" fill="{t['panel']}" stroke="{t['rule']}" stroke-width="1"/>
    <text x="193" y="207.5" text-anchor="middle" fill="{t['ink_secondary']}">Price Ladder</text>

    <rect x="254" y="192" width="118" height="24" rx="7" fill="{t['panel']}" stroke="{t['rule']}" stroke-width="1"/>
    <text x="313" y="207.5" text-anchor="middle" fill="{t['ink_secondary']}">Clearing Price</text>
  </g>

  <!-- CTA pill -->
  <rect x="36" y="228" width="234" height="26" rx="8" fill="{t['btn_bg']}"/>
  <text x="153" y="245" text-anchor="middle" font-family="{FONT_TEXT}" font-size="11.6" font-weight="600" fill="#ffffff">nimisha-auction.vercel.app  ↗</text>

  <!-- Right Panel: Supply & Demand Step Chart (inspired by the app's real mark!) -->
  <rect x="536" y="28" width="328" height="216" rx="18" fill="{t['panel']}" stroke="{t['rule']}" stroke-width="1"/>
  <text x="558" y="53" font-family="{FONT_MONO}" font-size="9.6" font-weight="600" fill="{t['ink_tertiary']}" letter-spacing="1.1">ORDER BOOK · CLEARING</text>
  <text x="842" y="53" text-anchor="end" font-family="{FONT_MONO}" font-size="9.2" fill="{t['accent']}">5:00 ROUND</text>

  <!-- Faint gridlines -->
  <g stroke="{t['rule_soft']}" stroke-width="1" stroke-dasharray="3 4">
    <line x1="564" y1="78" x2="840" y2="78"/>
    <line x1="564" y1="112" x2="840" y2="112"/>
    <line x1="564" y1="146" x2="840" y2="146"/>
    <line x1="564" y1="180" x2="840" y2="180"/>
  </g>
  <!-- Equilibrium crosshairs -->
  <line x1="564" y1="129" x2="702" y2="129" stroke="{t['clear']}" stroke-opacity="0.7" stroke-width="1.2" stroke-dasharray="3 3"/>
  <line x1="702" y1="129" x2="702" y2="196" stroke="{t['clear']}" stroke-opacity="0.7" stroke-width="1.2" stroke-dasharray="3 3"/>

  <!-- Axis -->
  <line x1="564" y1="196" x2="840" y2="196" stroke="{t['rule']}" stroke-width="1.2"/>
  <line x1="564" y1="70" x2="564" y2="196" stroke="{t['rule']}" stroke-width="1.2"/>

  <!-- Demand step curve (blue descending) -->
  <path d="M576,78 H618 V99 H660 V129 H702 V157 H748 V178 H796 V189 H830"
        fill="none" stroke="{t['demand']}" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/>
  <!-- Supply step curve (coral ascending) -->
  <path d="M576,186 H618 V171 H660 V149 H702 V129 H748 V106 H796 V86 H830"
        fill="none" stroke="{t['supply']}" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/>

  <!-- Uniform Clearing Price dot -->
  <circle cx="702" cy="129" r="11" fill="{t['clear']}" fill-opacity="0.22"/>
  <circle cx="702" cy="129" r="5.5" fill="{t['clear']}" stroke="{t['panel']}" stroke-width="2"/>

  <!-- Callout label in wide-open sky above clearing dot -->
  <line x1="702" y1="92" x2="702" y2="117" stroke="{t['clear']}" stroke-opacity="0.7" stroke-width="1"/>
  <rect x="652" y="71" width="100" height="21" rx="6" fill="{t['surface']}" stroke="{t['rule']}" stroke-width="0.9"/>
  <text x="702" y="84.5" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.6" font-weight="600" fill="{t['ink']}">Uniform Price</text>

  <!-- Legend -->
  <g font-family="{FONT_MONO}" font-size="9" font-weight="600">
    <circle cx="572" cy="220" r="3.5" fill="{t['demand']}"/>
    <text x="581" y="223" fill="{t['ink_secondary']}">Demand (Buy)</text>
    <circle cx="678" cy="220" r="3.5" fill="{t['supply']}"/>
    <text x="687" y="223" fill="{t['ink_secondary']}">Supply (Sell)</text>
    <circle cx="786" cy="220" r="3.5" fill="{t['clear']}"/>
    <text x="795" y="223" fill="{t['ink_secondary']}">Clear</text>
  </g>
</svg>"""


# ---------------------------------------------------------------------------
# 3. IMPACT & LEADERSHIP VISUALS (900 x 296)
# ---------------------------------------------------------------------------
def impact_svg(t: dict) -> str:
    metrics = [
        ("Smart Blind Shoe (2m detection)", 91, "91%", t["accent"]),
        ("Face Mask Detection CNN (10k+ imgs)", 90, "90%+", t["accent"]),
        ("Oracle AWR Bottleneck Discovery", 90, "90%+", t["series"][1]),
        ("Python ETL Processing Efficiency", 90, "90%+", t["series"][1]),
    ]
    bar_x, bar_w = 36, 486
    bars_xml = []
    for i, (label, pct, txt, col) in enumerate(metrics):
        by = 98 + i * 47
        fill_w = (pct / 100.0) * bar_w
        bars_xml.append(
            f'<text x="{bar_x}" y="{by}" font-family="{FONT_TEXT}" font-size="13" font-weight="500" fill="{t["ink"]}">{esc(label)}</text>'
            f'<text x="{bar_x + bar_w}" y="{by}" text-anchor="end" font-family="{FONT_MONO}" font-size="11.5" font-weight="700" fill="{t["accent"]}">{esc(txt)}</text>'
            f'<rect x="{bar_x}" y="{by + 9}" width="{bar_w}" height="9" rx="4.5" fill="{t["track"]}"/>'
            f'<rect x="{bar_x}" y="{by + 9}" width="{fill_w:.1f}" height="9" rx="4.5" fill="{col}"/>'
        )

    slices = [
        ("Student Council Events", 20, "20+"),
        ("Rotaract Club Events", 20, "20+"),
        ("Rural Tech Sessions", 20, "20+"),
        ("Book Club & Podcasts", 10, "10+"),
    ]
    total_ev = sum(v for _, v, _ in slices)
    cx, cy, r = 745, 118, 46
    circ = 2 * math.pi * r
    gap = 3.0
    offset = 0.0
    ring = []
    for i, (_, v, _) in enumerate(slices):
        seg = max(0.0, (v / total_ev) * circ - gap)
        ring.append(
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{t["series"][i]}" stroke-width="13" '
            f'stroke-dasharray="{seg:.2f} {circ - seg:.2f}" stroke-dashoffset="{-offset:.2f}" '
            f'stroke-linecap="round" transform="rotate(-90 {cx} {cy})"/>'
        )
        offset += (v / total_ev) * circ

    leg = []
    for i, (label, _, txt) in enumerate(slices):
        ly = 198 + i * 21
        leg.append(
            f'<circle cx="624" cy="{ly - 4}" r="3.8" fill="{t["series"][i]}"/>'
            f'<text x="636" y="{ly}" font-family="{FONT_TEXT}" font-size="12" font-weight="500" fill="{t["ink"]}">{esc(label)}</text>'
            f'<text x="866" y="{ly}" text-anchor="end" font-family="{FONT_MONO}" font-size="10.8" fill="{t["ink_tertiary"]}">{esc(txt)}</text>'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="900" height="296" viewBox="0 0 900 296" role="img" aria-label="Measured outcomes and leadership scale">
  <rect x="0.75" y="0.75" width="564.5" height="294.5" rx="22" fill="{t['surface']}" stroke="{t['rule']}" stroke-width="1"/>
  <text x="36" y="38" font-family="{FONT_MONO}" font-size="10.2" font-weight="600" fill="{t['ink_tertiary']}" letter-spacing="1.1">MEASURED OUTCOMES</text>
  <text x="522" y="38" text-anchor="end" font-family="{FONT_MONO}" font-size="10" fill="{t['ink_tertiary']}">REPORTED IN RESUME</text>
  <text x="36" y="66" font-family="{FONT_DISPLAY}" font-size="22" font-weight="700" fill="{t['ink']}" letter-spacing="-0.45">Consistent 90%+ precision &amp; efficiency</text>
  {''.join(bars_xml)}

  <rect x="586.75" y="0.75" width="312.5" height="294.5" rx="22" fill="{t['surface']}" stroke="{t['rule']}" stroke-width="1"/>
  <text x="618" y="38" font-family="{FONT_MONO}" font-size="10.2" font-weight="600" fill="{t['ink_tertiary']}" letter-spacing="1.1">CAMPUS &amp; OUTREACH</text>
  <circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{t['track']}" stroke-width="13"/>
  {''.join(ring)}
  <text x="{cx}" y="{cy + 4}" text-anchor="middle" font-family="{FONT_DISPLAY}" font-size="24" font-weight="700" fill="{t['ink']}" letter-spacing="-0.5">70+</text>
  <text x="{cx}" y="{cy + 19}" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.4" font-weight="600" fill="{t['ink_tertiary']}" letter-spacing="0.9">EVENTS</text>
  <line x1="618" y1="176" x2="866" y2="176" stroke="{t['rule_soft']}" stroke-width="1"/>
  {''.join(leg)}
</svg>"""


# ---------------------------------------------------------------------------
# 4. TECHNOLOGIES & TOOLS ICON GRID (900 x 284) — 6 cols x 3 rows = 18 tiles
# ---------------------------------------------------------------------------
def tech_icons_svg(t: dict) -> str:
    tools = [
        # Row 1: Languages & Web
        ("Python", "Language", '<path d="M9 5 C9 3.5 10.5 3 12 3 C13.5 3 15 3.5 15 5 V9 H9 V5 Z M9 19 C9 20.5 10.5 21 12 21 C13.5 21 15 20.5 15 19 V15 H9 V19 Z M5 9 H19 C20.5 9 21 10.2 21 12 C21 13.8 20.5 15 19 15 H5 C3.5 15 3 13.8 3 12 C3 10.2 3.5 9 5 9 Z"/>'),
        ("SQL / DBMS", "Database", '<ellipse cx="12" cy="5.5" rx="7.5" ry="2.8"/><path d="M4.5 5.5 V18.5 C4.5 20 7.8 21.3 12 21.3 C16.2 21.3 19.5 20 19.5 18.5 V5.5"/><path d="M4.5 12 C4.5 13.5 7.8 14.8 12 14.8 C16.2 14.8 19.5 13.5 19.5 12"/>'),
        ("Embedded C", "Hardware", '<rect x="6" y="6" width="12" height="12" rx="2"/><path d="M9 2 V6 M15 2 V6 M9 18 V22 M15 18 V22 M2 9 H6 M2 15 H6 M18 9 H22 M18 15 H22"/><text x="12" y="15" text-anchor="middle" font-size="8.5" font-weight="700" stroke="none" fill="{accent}">C</text>'),
        ("HTML5", "Web", '<path d="M4 3 L5.6 19 L12 21 L18.4 19 L20 3 Z"/><path d="M8 8 H16 M8.5 12 H15.5 L15 16 L12 17 L9 16"/>'),
        ("CSS3", "Styling", '<path d="M4 3 L5.6 19 L12 21 L18.4 19 L20 3 Z"/><path d="M8.5 8 H15.5 L14.5 16 L12 17 L9.5 16"/><line x1="8.8" y1="12" x2="15" y2="12"/>'),
        ("JavaScript", "Web App", '<rect x="3.5" y="3.5" width="17" height="17" rx="3"/><text x="12" y="16.5" text-anchor="middle" font-size="9" font-weight="800" stroke="none" fill="{accent}">JS</text>'),
        # Row 2: AI, ML & Data
        ("TensorFlow", "Deep Learning", '<path d="M12 3 L20 7.5 V11 L15.5 8.5 V12 L18 13.4 V16.5 L15.5 15 V21 L12 21 Z"/><path d="M12 3 L4 7.5 V11 L8.5 8.5 V21 L12 21"/>'),
        ("Keras", "Neural Nets", '<rect x="3.5" y="3.5" width="17" height="17" rx="3"/><path d="M9 7 V17 M15.5 7 L9.8 12 L15.8 17"/>'),
        ("CNN / Vision", "AI Models", '<path d="M2.5 12 C5.5 7 9 5.5 12 5.5 C15 5.5 18.5 7 21.5 12 C18.5 17 15 18.5 12 18.5 C9 18.5 5.5 17 2.5 12 Z"/><circle cx="12" cy="12" r="3"/>'),
        ("NLP / AI", "Research", '<path d="M4 6 A2 2 0 0 1 6 4 H18 A2 2 0 0 1 20 6 V14 A2 2 0 0 1 18 16 H9 L5 20 V16 H6 A2 2 0 0 1 4 14 Z"/><line x1="8" y1="9" x2="16" y2="9"/><line x1="8" y1="12.5" x2="13" y2="12.5"/>'),
        ("Oracle AWR", "Perf Tuning", '<path d="M4 17 L9 12 L13 15 L20 7"/><path d="M15.5 7 H20 V11.5"/>'),
        ("ETL Pipelines", "Data Ops", '<circle cx="5.5" cy="12" r="2.5"/><circle cx="12" cy="6.5" r="2.5"/><circle cx="12" cy="17.5" r="2.5"/><circle cx="18.5" cy="12" r="2.5"/><path d="M7.6 10.4 L9.9 8.1 M7.6 13.6 L9.9 15.9 M14.1 8.1 L16.4 10.4 M14.1 15.9 L16.4 13.6"/>'),
        # Row 3: Systems, IoT & Platforms
        ("Linux", "Systems / OS", '<rect x="3" y="4" width="18" height="16" rx="2.5"/><path d="M7 9.5 L10 12 L7 14.5"/><line x1="12" y1="14.5" x2="17" y2="14.5"/>'),
        ("ESP-32", "IoT Board", '<rect x="6" y="4" width="12" height="16" rx="2"/><circle cx="12" cy="10" r="2.5"/><line x1="9" y1="16" x2="15" y2="16"/>'),
        ("IoT Sensors", "Ultrasonic", '<path d="M5 16 A9 9 0 0 1 19 16"/><path d="M8.5 16 A5 5 0 0 1 15.5 16"/><circle cx="12" cy="17" r="1.6"/>'),
        ("Data Viz", "Charts", '<line x1="4" y1="19.5" x2="20" y2="19.5"/><rect x="6" y="12" width="3" height="7.5" rx="0.8"/><rect x="10.8" y="8" width="3" height="11.5" rx="0.8"/><rect x="15.6" y="4.5" width="3" height="15" rx="0.8"/>'),
        ("Git & GitHub", "Version Ctrl", '<circle cx="6.5" cy="6.5" r="2.2"/><circle cx="17.5" cy="6.5" r="2.2"/><circle cx="12" cy="17.5" r="2.2"/><path d="M6.5 8.7 V11 C6.5 13 9 13.5 12 15.3 M17.5 8.7 V11 C17.5 13 15 13.5 12 15.3"/>'),
        ("Vercel", "Deployment", '<polygon points="12,4 21,19.5 3,19.5"/>'),
    ]

    cols, rows = 6, 3
    tile_w, tile_h = 128, 66
    gx, gy = 12, 12
    # Total width = 6*128 + 5*12 = 768 + 60 = 828px -> exact x=36..864!
    tiles_xml = []
    for idx, (name, sub, icon) in enumerate(tools):
        c = idx % cols
        r = idx // cols
        x = 36 + c * (tile_w + gx)
        y = 32 + r * (tile_h + gy)
        rendered_icon = icon.replace("{accent}", t["accent"])
        tiles_xml.append(
            f'<rect x="{x}" y="{y}" width="{tile_w}" height="{tile_h}" rx="14" fill="{t["tile"]}" stroke="{t["rule_soft"]}" stroke-width="1"/>'
            f'<g transform="translate({x + 12}, {y + 21})" fill="none" stroke="{t["accent"]}" stroke-width="1.55" stroke-linecap="round" stroke-linejoin="round">'
            f'{rendered_icon}'
            f'</g>'
            f'<text x="{x + 41}" y="{y + 30}" font-family="{FONT_TEXT}" font-size="10.9" font-weight="600" fill="{t["ink"]}">{esc(name)}</text>'
            f'<text x="{x + 41}" y="{y + 44.5}" font-family="{FONT_TEXT}" font-size="9.4" fill="{t["ink_tertiary"]}">{esc(sub)}</text>'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="900" height="286" viewBox="0 0 900 286" role="img" aria-label="Technologies and Tools with icons">
  <rect x="0.75" y="0.75" width="898.5" height="284.5" rx="22" fill="{t['surface']}" stroke="{t['rule']}" stroke-width="1"/>
  {''.join(tiles_xml)}
</svg>"""


# ---------------------------------------------------------------------------
# 5. EXPERIENCE (900 x 312)
# ---------------------------------------------------------------------------
def experience_svg(t: dict) -> str:
    roles = [
        (
            "Elewayte",
            "Summer Intern · Data Science & AI",
            "Apr 2026 – Jun 2026",
            "Selected 1 of 10 interns awarded an Industrial Letter of Recommendation (LoR) for exemplary performance.",
            "Built a Face Mask Detection CNN (Keras & TensorFlow) on a 10k+ dataset achieving 90%+ accuracy with",
            "object localization and multi-face detection for public-health monitoring.",
        ),
        (
            "TechBerry Infotech Pvt Ltd",
            "Industrial Intern · Data Analyst  ·  India",
            "Apr 2022 – Jul 2022",
            "Engineered a Python Oracle AWR Report Analyzer and ETL routines parsing raw AWR/ASH database internals,",
            "cutting manual analysis effort and improving processing efficiency by 90%+.",
            "Designed visualization pipelines surfacing CPU, I/O, and wait-event bottlenecks for tuning decisions.",
        ),
    ]
    ys = [54, 186]
    rows = [f'<line x1="42" y1="{ys[0] - 6}" x2="42" y2="{ys[-1] - 6}" stroke="{t["rule"]}" stroke-width="1.5"/>']
    for i, (company, role, dates, l1, l2, l3) in enumerate(roles):
        y = ys[i]
        dot_fill = t["accent"] if i == 0 else t["panel"]
        dot_stroke = t["accent"] if i == 0 else t["ink_tertiary"]
        sep = f'<line x1="68" y1="{y + 102}" x2="864" y2="{y + 102}" stroke="{t["rule_soft"]}" stroke-width="1"/>' if i == 0 else ""
        rows.append(
            f'<circle cx="42" cy="{y - 6}" r="5.2" fill="{dot_fill}" stroke="{dot_stroke}" stroke-width="1.9"/>'
            f'<text x="68" y="{y}" font-family="{FONT_DISPLAY}" font-size="18.5" font-weight="700" fill="{t["ink"]}" letter-spacing="-0.35">{esc(company)}</text>'
            f'<text x="864" y="{y}" text-anchor="end" font-family="{FONT_MONO}" font-size="11.2" font-weight="500" fill="{t["ink_tertiary"]}">{esc(dates)}</text>'
            f'<text x="68" y="{y + 22}" font-family="{FONT_TEXT}" font-size="13.5" font-weight="500" fill="{t["ink_secondary"]}">{esc(role)}</text>'
            f'<text x="68" y="{y + 46}" font-family="{FONT_TEXT}" font-size="12.9" fill="{t["ink_tertiary"]}">{esc(l1)}</text>'
            f'<text x="68" y="{y + 64}" font-family="{FONT_TEXT}" font-size="12.9" fill="{t["ink_tertiary"]}">{esc(l2)}</text>'
            f'<text x="68" y="{y + 82}" font-family="{FONT_TEXT}" font-size="12.9" fill="{t["ink_tertiary"]}">{esc(l3)}</text>'
            f'{sep}'
        )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="900" height="312" viewBox="0 0 900 312" role="img" aria-label="Experience and Internships">
  <rect x="0.75" y="0.75" width="898.5" height="310.5" rx="22" fill="{t['surface']}" stroke="{t['rule']}" stroke-width="1"/>
  {''.join(rows)}
</svg>"""


# ---------------------------------------------------------------------------
# 6. PROJECT CARDS (442 x 226) — 12 projects = exact 6 x 2 Bento Grid
# ---------------------------------------------------------------------------
def project_card_svg(t: dict, category: str, title: str, lines: list[str], stack: str, tag_right: str, glyph: str) -> str:
    body = "\n  ".join(
        f'<text x="28" y="{114 + i * 21}" font-family="{FONT_TEXT}" font-size="13.4" fill="{t["ink_secondary"]}" letter-spacing="-0.08">{esc(line)}</text>'
        for i, line in enumerate(lines)
    )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="442" height="226" viewBox="0 0 442 226" role="img" aria-label="{esc(title)}">
  <rect x="0.75" y="0.75" width="440.5" height="224.5" rx="22" fill="{t['surface']}" stroke="{t['rule']}" stroke-width="1"/>
  <text x="28" y="40" font-family="{FONT_MONO}" font-size="10" font-weight="600" fill="{t['ink_tertiary']}" letter-spacing="1.0">{esc(category)}</text>

  <circle cx="394" cy="48" r="20" fill="{t['disc']}"/>
  <g transform="translate(380, 34)" fill="none" stroke="{t['accent']}" stroke-width="1.55" stroke-linecap="round" stroke-linejoin="round">
    {glyph}
  </g>

  <text x="28" y="79" font-family="{FONT_DISPLAY}" font-size="21.2" font-weight="700" fill="{t['ink']}" letter-spacing="-0.5">{esc(title)}</text>
  {body}

  <line x1="28" y1="176" x2="414" y2="176" stroke="{t['rule_soft']}" stroke-width="1"/>
  <text x="28" y="201" font-family="{FONT_TEXT}" font-size="11.4" font-weight="500" fill="{t['ink_tertiary']}">{esc(stack)}</text>
  <text x="414" y="201" text-anchor="end" font-family="{FONT_MONO}" font-size="10.4" font-weight="600" fill="{t['accent']}">{esc(tag_right)}</text>
</svg>"""


# ---------------------------------------------------------------------------
# 7. EDUCATION (900 x 356) — Complete 5-row academic journey
# ---------------------------------------------------------------------------
def education_svg(t: dict) -> str:
    rows_data = [
        (
            "University of Bristol, UK — Mumbai Enterprise Campus",
            "MSc in Fintech with Data Science · Engineering-led STEM Master’s Degree",
            "2027",
            "Pursuing",
            True,
        ),
        (
            "D Y Patil International University, Pune",
            "B.Tech, Computer Science & Engineering (AI & ML Specialization)",
            "2026",
            "6.64 / 10 · Top in Final Year",
            False,
        ),
        (
            "Seva Sadan’s Ramchand Kimatram Talreja College of Arts, Science & Commerce",
            "Higher Secondary Certificate (HSC) · Affiliated to University of Mumbai",
            "2022",
            "60 / 100 · Highest in IT",
            False,
        ),
        (
            "Fatima High School (Convent), Mumbai",
            "Secondary School Examination (SSC)",
            "2020",
            "88.20 / 100 · Top in Olympiads",
            False,
        ),
        (
            "Sister Nivedita English School",
            "Early Education · Nursery",
            "Nursery",
            "Foundation Years",
            False,
        ),
    ]
    rows = []
    for i, (inst, deg, yr, meta, active) in enumerate(rows_data):
        y = 52 + i * 62
        dot_col = t["accent"] if active else t["ink_tertiary"]
        sep = (
            f'<line x1="36" y1="{y + 32}" x2="864" y2="{y + 32}" stroke="{t["rule_soft"]}" stroke-width="1"/>'
            if i < len(rows_data) - 1 else ""
        )
        # Slightly smaller font only for the longest official college name so it clears the right year with generous air
        inst_size = "13.8" if len(inst) > 60 else "15.2"
        rows.append(
            f'<circle cx="42" cy="{y - 4}" r="3.8" fill="{dot_col}"/>'
            f'<text x="60" y="{y}" font-family="{FONT_DISPLAY}" font-size="{inst_size}" font-weight="700" fill="{t["ink"]}" letter-spacing="-0.25">{esc(inst)}</text>'
            f'<text x="60" y="{y + 19}" font-family="{FONT_TEXT}" font-size="12.1" fill="{t["ink_secondary"]}">{esc(deg)}</text>'
            f'<text x="864" y="{y}" text-anchor="end" font-family="{FONT_MONO}" font-size="11.2" font-weight="600" fill="{t["accent"] if active else t["ink_tertiary"]}">{esc(yr)}</text>'
            f'<text x="864" y="{y + 19}" text-anchor="end" font-family="{FONT_TEXT}" font-size="11.8" fill="{t["ink_tertiary"]}">{esc(meta)}</text>'
            f'{sep}'
        )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="900" height="346" viewBox="0 0 900 346" role="img" aria-label="Education">
  <rect x="0.75" y="0.75" width="898.5" height="344.5" rx="22" fill="{t['surface']}" stroke="{t['rule']}" stroke-width="1"/>
  {''.join(rows)}
</svg>"""


# ---------------------------------------------------------------------------
# 8. ACHIEVEMENTS & LEADERSHIP (900 x 332)
# ---------------------------------------------------------------------------
def leadership_svg(t: dict) -> str:
    achievements = [
        ("SIP National Hackathon (All India)", "Top 10 of 100+ campus teams — Women Safety App", "2024"),
        ("Industrial Letter of Recommendation", "Awarded to 1 of 10 interns for exemplary work", "2025–26"),
        ("8th Semester Research Excellence", "10 CGPA in 4/4 Capstone & research subjects", "2025"),
        ("IIT Bombay AI Workshop", "Hands-on foundations in Artificial Intelligence", "2025"),
        ("University Athletics", "Volleyball & Handball college representative", "2025"),
    ]
    roles = [
        ("Student Council", "Led 10 · 20+ events · 3K+ reach · 20+ campuses", "2025"),
        ("Rotaract Club of DYPIU", "Prof. Dev. Director · 20+ events organized", "2025"),
        ("Design & Publicity Teams", "Creative direction & large-scale fest execution", "2024"),
        ("Book Club", "10+ podcasts & readings with 300 students", "2023"),
        ("Rural Internship & Volunteering", "20+ rural tech sessions & fest coordination", "2022"),
    ]

    def render_col(items, x_start, x_end):
        out = []
        for i, (title, sub, yr) in enumerate(items):
            y = 88 + i * 48
            sep = f'<line x1="{x_start}" y1="{y + 20}" x2="{x_end}" y2="{y + 20}" stroke="{t["rule_soft"]}" stroke-width="1"/>' if i < len(items) - 1 else ""
            out.append(
                f'<circle cx="{x_start + 5}" cy="{y - 3}" r="3" fill="{t["accent"]}"/>'
                f'<text x="{x_start + 18}" y="{y - 2}" font-family="{FONT_TEXT}" font-size="13" font-weight="600" fill="{t["ink"]}" letter-spacing="-0.1">{esc(title)}</text>'
                f'<text x="{x_start + 18}" y="{y + 13}" font-family="{FONT_TEXT}" font-size="11.3" fill="{t["ink_tertiary"]}">{esc(sub)}</text>'
                f'<text x="{x_end}" y="{y - 2}" text-anchor="end" font-family="{FONT_MONO}" font-size="10.2" fill="{t["ink_tertiary"]}">{esc(yr)}</text>'
                f'{sep}'
            )
        return "".join(out)

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="900" height="332" viewBox="0 0 900 332" role="img" aria-label="Achievements, Leadership and Extracurriculars">
  <rect x="0.75" y="0.75" width="898.5" height="330.5" rx="22" fill="{t['surface']}" stroke="{t['rule']}" stroke-width="1"/>

  <text x="36" y="44" font-family="{FONT_DISPLAY}" font-size="14" font-weight="700" fill="{t['ink']}" letter-spacing="-0.2">Achievements &amp; Activities</text>
  <line x1="36" y1="58" x2="432" y2="58" stroke="{t['rule']}" stroke-width="1"/>
  {render_col(achievements, 36, 432)}

  <text x="468" y="44" font-family="{FONT_DISPLAY}" font-size="14" font-weight="700" fill="{t['ink']}" letter-spacing="-0.2">Positions of Responsibility</text>
  <line x1="468" y1="58" x2="864" y2="58" stroke="{t['rule']}" stroke-width="1"/>
  {render_col(roles, 468, 864)}
</svg>"""


GLYPHS = {
    "eye": '<path d="M2.5 14 C6 8 10 6 14 6 C18 6 22 8 25.5 14 C22 20 18 22 14 22 C10 22 6 20 2.5 14 Z"/><circle cx="14" cy="14" r="3.6"/>',
    "db": '<ellipse cx="14" cy="6.5" rx="9.5" ry="3.5"/><path d="M4.5 6.5 L4.5 21.5 C4.5 23.4 8.8 25 14 25 C19.2 25 23.5 23.4 23.5 21.5 L23.5 6.5"/><path d="M4.5 14 C4.5 15.9 8.8 17.5 14 17.5 C19.2 17.5 23.5 15.9 23.5 14"/>',
    "radar": '<circle cx="14" cy="14" r="10"/><circle cx="14" cy="14" r="5.5"/><circle cx="14" cy="14" r="1.5"/>',
    "home": '<path d="M3 13 L14 4 L25 13"/><path d="M6 11 L6 23 L22 23 L22 11"/><rect x="11" y="16" width="6" height="7"/>',
    "shield": '<path d="M14 2.5 L23.5 6.5 L23.5 13.5 C23.5 19.2 19.4 23.5 14 25.2 C8.6 23.5 4.5 19.2 4.5 13.5 L4.5 6.5 Z"/><path d="M10.5 13.8 L13 16.3 L17.8 11.2"/>',
    "award": '<circle cx="14" cy="10.5" r="6.5"/><path d="M10.2 16.2 L8.5 25 L14 22 L19.5 25 L17.8 16.2"/>',
    "news": '<rect x="3" y="4" width="22" height="20" rx="3"/><line x1="7" y1="9" x2="21" y2="9"/><line x1="7" y1="13.5" x2="15" y2="13.5"/><line x1="7" y1="17.5" x2="15" y2="17.5"/><rect x="17.5" y="12.5" width="3.5" height="6" rx="0.6"/>',
    "pulse": '<path d="M3 14 H8 L11 6 L15 22 L18 14 H25"/>',
    "train": '<rect x="7" y="4" width="14" height="16" rx="3"/><line x1="7" y1="13" x2="21" y2="13"/><circle cx="10.5" cy="16.5" r="1"/><circle cx="17.5" cy="16.5" r="1"/><path d="M10 20 L7.5 24 M18 20 L20.5 24"/>',
    "plane": '<path d="M25 14 L18 14 L12 4 H9.5 L12.5 14 H7 L5 11 H3 L4.5 14 L3 17 H5 L7 14 H12.5 L9.5 24 H12 L18 14"/>',
    "terminal": '<rect x="3" y="4" width="22" height="20" rx="3"/><path d="M8 10 L12 14 L8 18"/><line x1="14" y1="18" x2="20" y2="18"/>',
    "globe": '<circle cx="14" cy="14" r="10"/><ellipse cx="14" cy="14" rx="4.5" ry="10"/><line x1="4" y1="14" x2="24" y2="14"/>',
}

# To add a new project later, append a tuple here and run:
#   python3 scripts/generate_assets.py
PROJECTS = [
    ("proj-fakenews", "FINAL YEAR PROJECT · AI / NLP", "AI Fake News Detection", [
        "Final-year AI project applying machine learning",
        "and NLP techniques to analyze articles, detect",
        "misinformation patterns, and flag fake news.",
    ], "Python · AI / ML · NLP", "FINAL YEAR", GLYPHS["news"]),
    ("proj-mask", "DATA SCIENCE · ELEWAYTE", "Face Mask Detection CNN", [
        "Deep learning model trained on 10k+ images",
        "with Keras & TensorFlow for multi-face",
        "localization and confidence scoring.",
    ], "Python · Keras · TensorFlow", "90%+ ACC", GLYPHS["eye"]),
    ("proj-awr", "DATA ANALYTICS · TECHBERRY", "Oracle AWR Analyzer & ETL", [
        "Automated Python ETL parsing Oracle AWR/ASH",
        "reports to visualize CPU, I/O, and wait-event",
        "bottlenecks for faster database tuning.",
    ], "Python · ETL · Oracle AWR", "90%+ GAIN", GLYPHS["db"]),
    ("proj-disease", "AI · HEALTHCARE ML", "Disease Detection System", [
        "Machine learning classification project focused",
        "on automated disease prediction workflows",
        "and data-driven healthcare decision support.",
    ], "Python · Machine Learning", "AI MODEL", GLYPHS["pulse"]),
    ("proj-shoe", "IOT · JAN–MAR 2026", "Smart Blind Shoe", [
        "Hardware and software assistive footwear",
        "built with ESP-32, Embedded C, and ultrasonic",
        "sensors for obstacle detection within 2m.",
    ], "ESP-32 · Embedded C · Sensors", "91% ACC", GLYPHS["radar"]),
    ("proj-train", "IOT PROTOTYPE · SAFETY", "Train Accident Prevention", [
        "Embedded hardware prototype designed for",
        "railway obstacle detection, early alerts,",
        "and proactive collision-prevention safety.",
    ], "Sensors · Embedded Prototype", "PROTOTYPE", GLYPHS["train"]),
    ("proj-safety", "HACKATHON · 2024", "Women Safety Application", [
        "Developed during the All India Level SIP",
        "National Hackathon, placing Top 10 out of",
        "100+ participating campus teams.",
    ], "App · SIP National Hackathon", "TOP 10/100+", GLYPHS["shield"]),
    ("proj-home", "IOT · JAN–MAR 2022", "Smart Home Simulation", [
        "Centralized Wi-Fi IoT automation system for",
        "remote temperature/humidity monitoring and",
        "multi-sensor appliance control.",
    ], "ESP-32 · Wi-Fi IoT · Sensors", "LIVE PROJ", GLYPHS["home"]),
    ("proj-travel", "DBMS · FULL-STACK WEB", "Traveling Website (DBMS)", [
        "Database-backed travel website managing",
        "destinations, itineraries, bookings, and",
        "structured relational query workflows.",
    ], "SQL · DBMS · Web Stack", "DBMS PROJ", GLYPHS["plane"]),
    ("proj-linux", "SYSTEM SOFTWARE · OS", "System Software Linux Project", [
        "Operating-systems project exploring Linux",
        "system software concepts, process workflows,",
        "shell utilities, and low-level tooling.",
    ], "Linux · System Software", "OS PROJECT", GLYPHS["terminal"]),
    ("proj-company", "WEB DEVELOPMENT", "Company Website", [
        "Responsive multi-section company website",
        "built for clear brand communication, clean",
        "layout structure, and accessible navigation.",
    ], "HTML · CSS · JavaScript", "WEB SITE", GLYPHS["globe"]),
    ("proj-capstone", "RESEARCH · 8TH SEM 2025", "Capstone & AI Research", [
        "Exceptional final-year research and capstone",
        "work at DYPIU (AI & ML specialization) with",
        "perfect 10 CGPA across 4/4 subjects.",
    ], "AI/ML · Research · Capstone", "10.0 CGPA", GLYPHS["award"]),
]


def main() -> None:
    if OUT_DIR.exists():
        shutil.rmtree(OUT_DIR)
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    count = 0
    for mode, t in THEMES.items():
        save_svg(f"hero-v2-{mode}.svg", hero_svg(t))
        save_svg(f"spotlight-auction-{mode}.svg", spotlight_auction_svg(t))
        save_svg(f"impact-{mode}.svg", impact_svg(t))
        save_svg(f"tech-icons-{mode}.svg", tech_icons_svg(t))
        save_svg(f"experience-{mode}.svg", experience_svg(t))
        save_svg(f"education-{mode}.svg", education_svg(t))
        save_svg(f"leadership-{mode}.svg", leadership_svg(t))
        count += 7
        for slug, cat, title, lines, stack, right, glyph in PROJECTS:
            save_svg(f"{slug}-{mode}.svg", project_card_svg(t, cat, title, lines, stack, right, glyph))
            count += 1
    print(f"Generated and XML-validated {count} SVGs in {OUT_DIR}")


if __name__ == "__main__":
    main()
