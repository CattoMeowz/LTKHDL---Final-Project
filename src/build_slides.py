"""
Build the 16:9 presentation slide deck (HTML + slides.pdf) matching DESIGN.md
(modeled after ``sample_slides.pdf``: #191919, #ffffff, #7fadf7, #ced9e2).

This script:
1. Extracts PNG chart outputs embedded in ``notebooks/*.ipynb`` into
   ``data/processed/figures/slides/``.
2. Generates a 14-slide HTML presentation at ``data/processed/slides/slides.html``
   using the Cartoon Blue Minitheme visual system documented in ``DESIGN.md``.
3. Compiles ``slides.pdf`` in the repository root using headless Chrome/Edge.

Usage:
    python src/build_slides.py
    python src/build_slides.py --html-only
"""

from __future__ import annotations

import argparse
import base64
import html
import json
import os
import shutil
import subprocess
import urllib.parse
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
NOTEBOOKS_DIR = ROOT_DIR / "notebooks"
FIGURES_DIR = ROOT_DIR / "data" / "processed" / "figures" / "slides"
SLIDES_DIR = ROOT_DIR / "data" / "processed" / "slides"
HTML_PATH = SLIDES_DIR / "slides.html"
PDF_PATH = ROOT_DIR / "slides.pdf"
PPTX_PATH = ROOT_DIR / "slides.pptx"

# Palette from DESIGN.md (sample_slides.pdf p. 26)
INK = "#191919"
WHITE = "#ffffff"
BLUE = "#7fadf7"
SLATE = "#ced9e2"


def extract_notebook_figures(notebooks_dir: Path, out_dir: Path) -> dict[str, Path]:
    """Extract embedded PNG images from all notebooks into ``out_dir``."""
    out_dir.mkdir(parents=True, exist_ok=True)
    extracted: dict[str, Path] = {}

    for nb_path in sorted(notebooks_dir.glob("*.ipynb")):
        with nb_path.open("r", encoding="utf-8") as fh:
            nb = json.load(fh)

        fig_idx = 0
        for cell in nb.get("cells", []):
            if cell.get("cell_type") != "code":
                continue
            for output in cell.get("outputs", []):
                b64_data = output.get("data", {}).get("image/png")
                if not b64_data:
                    continue
                fig_idx += 1
                filename = f"{nb_path.stem}__fig{fig_idx}.png"
                target = out_dir / filename
                raw_bytes = base64.b64decode(
                    "".join(b64_data) if isinstance(b64_data, list) else b64_data
                )
                target.write_bytes(raw_bytes)
                extracted[filename] = target

    return extracted


def find_browser_executable() -> str | None:
    """Locate Chrome or Microsoft Edge for headless HTML-to-PDF rendering."""
    candidates = [
        shutil.which("chrome"),
        shutil.which("google-chrome"),
        shutil.which("msedge"),
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    ]
    for path in candidates:
        if path and Path(path).is_file():
            return str(path)
    return None


def fig_uri(filename: str) -> str:
    """Return a relative URI from ``SLIDES_DIR`` to an extracted slide figure."""
    rel = os.path.relpath(FIGURES_DIR / filename, start=SLIDES_DIR)
    return rel.replace("\\", "/")


def doodle_pattern_data_uri() -> str:
    """Create the repeating Memphis doodle SVG background matching sample_slides.pdf."""
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="160" height="160" viewBox="0 0 160 160">
      <rect width="160" height="160" fill="{WHITE}"/>
      <g fill="none" stroke="{BLUE}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" opacity="0.30">
        <circle cx="24" cy="24" r="7"/>
        <polygon points="74,16 86,32 66,34"/>
        <path d="M116 20 q12 10 22 -2"/>
        <path d="M18 72 l8 -8 l8 8 l8 -8"/>
        <circle cx="78" cy="78" r="5"/>
        <path d="M126 64 c10 2 14 14 4 22"/>
        <polygon points="34,120 46,138 22,136"/>
        <path d="M78 134 l10 -9 l8 10 l10 -8"/>
        <circle cx="136" cy="126" r="8"/>
      </g>
      <g fill="{BLUE}" opacity="0.30">
        <circle cx="52" cy="48" r="2.6"/>
        <circle cx="104" cy="54" r="2.6"/>
        <circle cx="54" cy="102" r="2.6"/>
        <circle cx="144" cy="92" r="2.6"/>
        <circle cx="14" cy="146" r="2.6"/>
      </g>
    </svg>"""
    return "data:image/svg+xml," + urllib.parse.quote(svg)


def corner_decor_svg(variant: int) -> str:
    """Return subtle organic corner blobs hugging the outer margins without overlapping content."""
    paws = (
        '<g fill="#ffffff" opacity="0.92">'
        '<ellipse cx="52" cy="48" rx="8" ry="6"/>'
        '<circle cx="41" cy="37" r="3"/><circle cx="50" cy="34" r="3"/><circle cx="60" cy="37" r="3"/>'
        '</g>'
    )
    if variant % 3 == 0:
        return f"""
        <svg class="decor-layer" viewBox="0 0 1280 720" preserveAspectRatio="none">
          <path d="M-20,-20 L135,-20 C120,45 75,85 -20,105 Z" fill="{BLUE}"/>
          <path d="M1060,-20 L1300,-20 L1300,125 C1215,125 1165,60 1060,-20 Z" fill="{INK}"/>
          <g transform="translate(1135, 10) scale(0.9)">{paws}</g>
          <path d="M-20,615 C55,615 105,665 120,740 L-20,740 Z" fill="{SLATE}"/>
          <path d="M1125,740 C1155,665 1215,625 1300,630 L1300,740 Z" fill="{BLUE}"/>
        </svg>"""
    if variant % 3 == 1:
        return f"""
        <svg class="decor-layer" viewBox="0 0 1280 720" preserveAspectRatio="none">
          <path d="M-20,-20 L150,-20 C125,55 60,90 -20,130 Z" fill="{SLATE}"/>
          <path d="M1105,-20 L1300,-20 L1300,105 C1225,115 1155,70 1105,-20 Z" fill="{BLUE}"/>
          <path d="M-20,585 C60,600 110,655 130,740 L-20,740 Z" fill="{INK}"/>
          <g transform="translate(6, 625) scale(0.85)">{paws}</g>
          <path d="M1130,740 C1160,675 1220,640 1300,645 L1300,740 Z" fill="{SLATE}"/>
        </svg>"""
    return f"""
    <svg class="decor-layer" viewBox="0 0 1280 720" preserveAspectRatio="none">
      <path d="M-20,-20 L115,-20 C100,48 55,95 -20,115 Z" fill="{INK}"/>
      <path d="M1070,-20 L1300,-20 L1300,115 C1205,130 1140,70 1070,-20 Z" fill="{SLATE}"/>
      <path d="M-20,595 C45,600 95,655 110,740 L-20,740 Z" fill="{BLUE}"/>
      <path d="M1120,740 C1155,650 1220,615 1300,615 L1300,740 Z" fill="{INK}"/>
      <g transform="translate(1175, 642) scale(0.9)">{paws}</g>
    </svg>"""


def cartoon_cat_svg(speech: str = "DATA!") -> str:
    """Minimalist blue cartoon cat illustration styled after sample_slides.pdf."""
    return f"""
    <svg viewBox="0 0 320 330" class="cat-svg">
      <!-- Grey cushion base -->
      <path d="M35,310 Q45,235 165,235 Q285,235 295,310 Z" fill="{SLATE}"/>
      <!-- Speech bubble -->
      <path d="M15,48 Q15,15 78,15 Q138,15 138,48 Q138,76 92,78 L112,102 L72,79 Q15,78 15,48 Z" fill="{INK}"/>
      <text x="76" y="54" text-anchor="middle" fill="{WHITE}" font-family="Nunito, Segoe UI, sans-serif" font-weight="800" font-size="18">{html.escape(speech)}</text>
      <!-- Tail -->
      <path d="M225,270 Q285,265 276,210 Q270,185 252,195 Q242,202 248,225 Q255,245 220,252 Z" fill="{INK}"/>
      <!-- Cat body -->
      <path d="M95,295 L108,168 Q112,135 145,135 L195,135 Q228,135 235,172 L248,295 Z" fill="{BLUE}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>
      <!-- Dark front paw shadow -->
      <path d="M108,215 L125,295 L98,295 Z" fill="{INK}"/>
      <!-- Head -->
      <path d="M122,145 Q116,95 142,84 L138,42 L166,74 Q182,70 198,74 L224,42 L220,84 Q246,96 238,145 Q230,175 180,175 Q130,175 122,145 Z" fill="{BLUE}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>
      <!-- Inner ears -->
      <polygon points="143,53 145,76 159,74" fill="{INK}"/>
      <polygon points="218,53 202,74 216,76" fill="{INK}"/>
      <!-- Happy eyes & smile -->
      <path d="M152,114 Q160,106 168,114" fill="none" stroke="{INK}" stroke-width="3.5" stroke-linecap="round"/>
      <path d="M194,114 Q202,106 210,114" fill="none" stroke="{INK}" stroke-width="3.5" stroke-linecap="round"/>
      <polygon points="177,125 185,125 181,131" fill="{INK}"/>
      <path d="M170,136 Q181,150 192,136" fill="{INK}"/>
      <!-- Whiskers -->
      <path d="M136,120 L108,114 M134,128 L104,128 M136,136 L110,144" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>
      <path d="M226,120 L254,114 M228,128 L258,128 M226,136 L252,144" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>
      <!-- Yarn ball -->
      <circle cx="52" cy="285" r="18" fill="{BLUE}" stroke="{INK}" stroke-width="3"/>
      <path d="M38,278 Q52,292 66,278 M42,294 Q55,274 64,292 M70,287 Q95,298 118,285" fill="none" stroke="{INK}" stroke-width="2.5" stroke-linecap="round"/>
    </svg>"""


def burst_svg(color: str = BLUE) -> str:
    """Three-ray comic burst accent used next to titles/numbers in sample_slides.pdf."""
    return f"""<svg width="38" height="32" viewBox="0 0 38 32" style="display:inline-block; vertical-align:middle;">
      <path d="M8,26 L3,12 M19,23 L19,4 M30,26 L35,12" stroke="{color}" stroke-width="4" stroke-linecap="round"/>
    </svg>"""


def icon_svg(kind: str) -> str:
    """Minimalist white stroke SVG icons inside #191919 circles (sample_slides.pdf p. 7–9, 34)."""
    paths = {
        "warn": '<path d="M12 4 L21 19 H3 Z M12 10 V14 M12 17.2 h0.01"/>',
        "shield": '<path d="M12 3 L19 6 V12 C19 16.5 16 19.5 12 21 C8 19.5 5 16.5 5 12 V6 Z M9.5 12 L11.2 13.8 L15 10"/>',
        "chart": '<path d="M4 20 H20 M7 16 V11 M12 16 V7 M17 16 V13"/>',
        "search": '<circle cx="11" cy="11" r="6"/><path d="M16 16 L20 20"/>',
        "clock": '<circle cx="12" cy="12" r="8"/><path d="M12 8 V12 L15 14"/>',
        "text": '<path d="M5 7 H19 M5 12 H15 M5 17 H12"/>',
        "check": '<circle cx="12" cy="12" r="8"/><path d="M8.5 12.2 L11 14.7 L15.5 9.8"/>',
        "users": '<circle cx="9" cy="9" r="3"/><path d="M4 19 C4 16 6.2 14.5 9 14.5 C11.8 14.5 14 16 14 19"/><circle cx="16.5" cy="10" r="2.3"/><path d="M15 14.5 C17.5 14.7 19.5 16.2 19.5 19"/>',
    }
    p = paths.get(kind, paths["chart"])
    return f'<svg viewBox="0 0 24 24" width="32" height="32" fill="none" stroke="{WHITE}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">{p}</svg>'


def render_css() -> str:
    """Return CSS implementing the exact DESIGN.md specification."""
    pattern_uri = doodle_pattern_data_uri()
    return f"""
    @import url('https://fonts.googleapis.com/css2?family=Nunito:wght@500;600;700;800;900&display=swap');

    @page {{
      size: 13.333in 7.5in;
      margin: 0;
    }}
    * {{
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }}
    html, body {{
      background: #e5ecf4;
      font-family: "Nunito", "Segoe UI", Arial, sans-serif;
      color: {INK};
      -webkit-print-color-adjust: exact;
      print-color-adjust: exact;
    }}
    .deck {{
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 18px;
      padding: 18px 0;
    }}
    .slide {{
      width: 13.333in;
      height: 7.5in;
      position: relative;
      overflow: hidden;
      background-color: {WHITE};
      background-image: url("{pattern_uri}");
      background-size: 160px 160px;
      box-shadow: 0 8px 28px rgba(25, 25, 25, 0.16);
      page-break-after: always;
      break-after: page;
    }}
    .slide:last-child {{
      page-break-after: auto;
      break-after: auto;
    }}
    @media print {{
      html, body {{ background: {WHITE}; }}
      .deck {{ gap: 0; padding: 0; display: block; }}
      .slide {{ box-shadow: none; margin: 0; }}
    }}

    /* Tilted white frame border (signature of sample_slides.pdf) */
    .frame-box {{
      position: absolute;
      top: 0.40in;
      left: 0.56in;
      right: 0.56in;
      bottom: 0.42in;
      background: {WHITE};
      border: 3.5px solid {INK};
      transform: rotate(-0.55deg);
      z-index: 1;
    }}
    .frame-box--alt {{
      transform: rotate(0.55deg);
    }}
    .decor-layer {{
      position: absolute;
      inset: 0;
      width: 100%;
      height: 100%;
      z-index: 2;
      pointer-events: none;
    }}
    .stage {{
      position: relative;
      z-index: 3;
      width: 100%;
      height: 100%;
      padding: 0.70in 0.96in 0.80in 0.96in;
      display: flex;
      flex-direction: column;
    }}

    /* Header & Footer inside frame */
    .hdr {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 14px;
      flex-shrink: 0;
    }}
    .hdr-title {{
      font-size: 32px;
      font-weight: 800;
      line-height: 1.15;
      color: {INK};
    }}
    .hdr-title .blue {{ color: {BLUE}; }}
    .hdr-center {{
      text-align: center;
      width: 100%;
    }}
    .pill-speaker {{
      background: {INK};
      color: {WHITE};
      font-size: 14.5px;
      font-weight: 700;
      padding: 6px 16px;
      border-radius: 999px;
      white-space: nowrap;
    }}
    .pill-kicker {{
      display: inline-block;
      background: {SLATE};
      color: {INK};
      font-size: 13px;
      font-weight: 800;
      padding: 3px 12px;
      border-radius: 999px;
      margin-bottom: 4px;
      letter-spacing: 0.03em;
    }}
    .ftr {{
      position: absolute;
      bottom: 0.50in;
      left: 1.55in;
      right: 1.55in;
      display: flex;
      justify-content: space-between;
      font-size: 12.5px;
      font-weight: 700;
      color: #64748b;
      z-index: 4;
    }}

    /* Cover Layout (Page 1) */
    .cover-wrap {{
      flex: 1;
      display: grid;
      grid-template-columns: 1.28fr 0.72fr;
      align-items: center;
      gap: 20px;
    }}
    .cover-title {{
      font-size: 48px;
      font-weight: 900;
      line-height: 1.12;
      color: {INK};
      position: relative;
    }}
    .cover-title .blue {{ color: {BLUE}; }}
    .dark-pill {{
      display: inline-block;
      background: {INK};
      color: {WHITE};
      font-size: 19px;
      font-weight: 700;
      padding: 13px 24px;
      border-radius: 16px;
      margin-top: 22px;
      line-height: 1.35;
    }}
    .member-row {{
      display: flex;
      gap: 12px;
      margin-top: 22px;
      flex-wrap: wrap;
    }}
    .member-chip {{
      border: 2.5px solid {INK};
      background: {WHITE};
      border-radius: 14px;
      padding: 8px 14px;
      font-size: 15px;
      font-weight: 800;
      color: {INK};
    }}
    .member-chip span {{ color: {BLUE}; }}
    .cat-svg {{
      width: 100%;
      max-height: 360px;
      display: block;
      margin: 0 auto;
    }}

    /* Layout Helpers */
    .body {{
      flex: 1;
      min-height: 0;
      display: flex;
      flex-direction: column;
      gap: 16px;
    }}
    .split-38-62 {{
      flex: 1;
      min-height: 0;
      display: grid;
      grid-template-columns: 0.74fr 1.26fr;
      gap: 24px;
      align-items: center;
    }}
    .cols-2 {{
      flex: 1;
      min-height: 0;
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 22px;
    }}
    .cols-3 {{
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 18px;
    }}

    /* Bullet list with #7fadf7 dots (Page 6) */
    ul.cat-bullets {{
      list-style: none;
      display: flex;
      flex-direction: column;
      gap: 14px;
    }}
    ul.cat-bullets li {{
      position: relative;
      padding-left: 22px;
      font-size: 20px;
      font-weight: 600;
      line-height: 1.36;
      color: {INK};
    }}
    ul.cat-bullets li::before {{
      content: "•";
      position: absolute;
      left: 0;
      top: -2px;
      color: {BLUE};
      font-size: 26px;
      font-weight: 900;
    }}

    /* Circle badges (Page 3, 7, 8) */
    .toc-grid {{
      flex: 1;
      display: grid;
      grid-template-columns: 1fr 1fr;
      grid-template-rows: repeat(3, 1fr);
      gap: 16px 34px;
      align-items: center;
      padding: 6px 14px;
    }}
    .toc-item {{
      display: flex;
      align-items: center;
      gap: 18px;
    }}
    .circle-num {{
      width: 66px;
      height: 66px;
      border-radius: 50%;
      background: {INK};
      color: {WHITE};
      font-size: 24px;
      font-weight: 800;
      display: flex;
      align-items: center;
      justify-content: center;
      flex-shrink: 0;
    }}
    .circle-icon {{
      width: 68px;
      height: 68px;
      border-radius: 50%;
      background: {INK};
      display: flex;
      align-items: center;
      justify-content: center;
      margin: 0 auto 10px auto;
      flex-shrink: 0;
    }}
    .toc-title {{
      font-size: 21px;
      font-weight: 800;
      color: {INK};
      line-height: 1.2;
    }}
    .toc-sub {{
      font-size: 16px;
      font-weight: 600;
      color: #475569;
      margin-top: 2px;
    }}

    /* Big Number Spotlight (Page 17, 18, 19) */
    .hero-center {{
      flex: 1;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      gap: 14px;
      text-align: center;
    }}
    .big-num {{
      font-size: 86px;
      font-weight: 900;
      line-height: 1;
      color: {INK};
      letter-spacing: -0.02em;
    }}
    .big-num .blue {{ color: {BLUE}; }}
    .ring-row {{
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 24px;
      width: 100%;
      margin-top: 10px;
    }}
    .ring-card {{
      display: flex;
      flex-direction: column;
      align-items: center;
      text-align: center;
      gap: 6px;
    }}
    .ring-val {{
      font-size: 32px;
      font-weight: 900;
      color: {INK};
      border: 4px solid {INK};
      background: {SLATE};
      border-radius: 999px;
      padding: 8px 24px;
    }}
    .ring-val--blue {{ background: {BLUE}; }}
    .ring-val--white {{ background: {WHITE}; }}
    .ring-lbl {{
      font-size: 18px;
      font-weight: 800;
      color: {INK};
    }}
    .ring-sub {{
      font-size: 15px;
      font-weight: 600;
      color: #475569;
    }}

    /* Stat pills & Figure Frame */
    .stat-pill {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      border: 3px solid {INK};
      border-radius: 16px;
      padding: 12px 18px;
      background: {WHITE};
    }}
    .stat-pill--blue {{ background: rgba(127, 173, 247, 0.22); }}
    .stat-pill .lbl {{ font-size: 19px; font-weight: 800; color: {INK}; }}
    .stat-pill .val {{ font-size: 26px; font-weight: 900; color: {INK}; }}
    .stat-pill .val-blue {{ color: #2563eb; }}

    .fig-frame {{
      border: 2.5px solid {INK};
      border-radius: 14px;
      background: {WHITE};
      padding: 10px 14px;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      min-height: 0;
      flex: 1;
      height: 100%;
      overflow: hidden;
      gap: 6px;
    }}
    .fig-frame img {{
      max-width: 100%;
      max-height: calc(100% - 22px);
      object-fit: contain;
      display: block;
    }}
    .fig-cap {{
      font-size: 14px;
      font-weight: 700;
      color: #475569;
      text-align: center;
      flex-shrink: 0;
    }}

    /* Comparison Table (Page 16) */
    table.sample-tbl {{
      width: 100%;
      border-collapse: collapse;
      border: 3px solid {INK};
      flex: 1;
    }}
    table.sample-tbl td {{
      border: 2.5px solid {INK};
      padding: 12px 18px;
      font-size: 19.5px;
      font-weight: 700;
      vertical-align: middle;
    }}
    table.sample-tbl td.col-dark {{
      background: {INK};
      color: {WHITE};
      width: 110px;
      text-align: center;
      font-size: 24px;
      font-weight: 900;
    }}
    table.sample-tbl td.col-tag {{
      background: {SLATE};
      width: 195px;
      font-size: 18px;
      font-weight: 800;
      text-align: center;
    }}
    .blue-hl {{ color: #2563eb; font-weight: 900; }}

    /* Timeline / 3-step progression (Page 14) */
    .stage-row {{
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 18px;
      align-items: center;
    }}
    .stage-card {{
      border: 3px solid {INK};
      border-radius: 16px;
      padding: 12px 16px;
      text-align: center;
      background: {WHITE};
    }}
    .stage-card--blue {{ background: rgba(127, 173, 247, 0.20); }}
    .stage-pill {{
      display: inline-block;
      background: {INK};
      color: {WHITE};
      font-size: 14px;
      font-weight: 800;
      padding: 4px 14px;
      border-radius: 999px;
      margin-bottom: 6px;
    }}
    .stage-val {{
      font-size: 30px;
      font-weight: 900;
      color: {INK};
      line-height: 1.1;
    }}
    .stage-sub {{
      font-size: 14.5px;
      font-weight: 700;
      color: #475569;
      margin-top: 3px;
    }}
    code {{
      font-family: Consolas, monospace;
      background: {SLATE};
      color: {INK};
      padding: 1px 6px;
      border-radius: 6px;
      font-size: 0.9em;
    }}
    """


def slide_shell(
    slide_no: int,
    total: int,
    variant: int,
    inner_html: str,
    show_footer: bool = True,
) -> str:
    alt = " frame-box--alt" if variant % 2 == 1 else ""
    ftr = (
        f'<div class="ftr">'
        f'  <span>CSC17104 · LinkedIn Data Science Job Postings (2024)</span>'
        f'  <span>{slide_no} / {total}</span>'
        f'</div>'
        if show_footer
        else ""
    )
    return (
        f'<section class="slide">'
        f'  <div class="frame-box{alt}"></div>'
        f'  {corner_decor_svg(variant)}'
        f'  <div class="stage">{inner_html}</div>'
        f'  {ftr}'
        f'</section>'
    )


def header_block(kicker: str, title_html: str, speaker: str, center: bool = False) -> str:
    if center:
        return (
            f'<div class="hdr">'
            f'  <div class="hdr-center">'
            f'    <div class="pill-kicker">{html.escape(kicker)}</div>'
            f'    <div class="hdr-title">{title_html}</div>'
            f'  </div>'
            f'</div>'
        )
    return (
        f'<div class="hdr">'
        f'  <div>'
        f'    <div class="pill-kicker">{html.escape(kicker)}</div>'
        f'    <div class="hdr-title">{title_html}</div>'
        f'  </div>'
        f'  <div class="pill-speaker">{html.escape(speaker)}</div>'
        f'</div>'
    )


def build_slides_html() -> str:
    """Assemble the 14-slide presentation deck in the sample_slides.pdf design."""
    total = 14
    slides: list[str] = []

    # Slide 1: Cover (Page 1 archetype)
    slides.append(slide_shell(
        1, total, 0,
        f"""
        <div class="cover-wrap">
          <div>
            <div class="pill-kicker">CSC17104 · ĐỒ ÁN CUỐI KỲ</div>
            <div class="cover-title">
              Khảo Sát <span class="blue">Kỹ Năng</span><br/>
              &amp; Cơ Hội Việc Làm<br/>
              Ngành <span class="blue">Dữ Liệu</span> {burst_svg()}
            </div>
            <div class="dark-pill">12.217 tin tuyển dụng LinkedIn (2024) · 15 phút trình bày</div>
            <div class="member-row">
              <div class="member-chip">Phúc · <span>24120123</span></div>
              <div class="member-chip">Tân · <span>24120135</span></div>
              <div class="member-chip">Tuấn · <span>24120153</span></div>
            </div>
          </div>
          <div>{cartoon_cat_svg("DATA!")}</div>
        </div>
        """,
        show_footer=False,
    ))

    # Slide 2: 3.1 Big Number Spotlight (Page 18 + 17 archetype)
    slides.append(slide_shell(
        2, total, 1,
        header_block("Mục 3.1 · Thu thập dữ liệu", 'Bối Cảnh &amp; <span class="blue">Thiên Lệch</span> Nguồn Dữ Liệu', "Võ Hoàng Phúc")
        + f"""
        <div class="hero-center">
          <div class="big-num">12<span class="blue">.</span>217 {burst_svg()}</div>
          <div class="dark-pill" style="margin-top:0;">Tin tuyển dụng khớp 1–1 trên 3 bảng · Kaggle ODC-By 1.0 (12–17/01/2024)</div>
          <div class="ring-row">
            <div class="ring-card">
              <div class="ring-val ring-val--blue">84,24%</div>
              <div class="ring-lbl">Truy vấn tại Mỹ</div>
              <div class="ring-sub">99,76% gắn nhãn Onsite</div>
            </div>
            <div class="ring-card">
              <div class="ring-val">89,38%</div>
              <div class="ring-lbl">Cấp bậc Mid senior</div>
              <div class="ring-sub">Associate chỉ có 10,62%</div>
            </div>
            <div class="ring-card">
              <div class="ring-val ring-val--white">3.947</div>
              <div class="ring-lbl">Công ty phân biệt</div>
              <div class="ring-sub">Kiểm chứng theo cụm công ty</div>
            </div>
          </div>
        </div>
        """,
    ))

    # Slide 3: 3.2 Split List + Visual (Page 6 archetype)
    slides.append(slide_shell(
        3, total, 2,
        header_block("Mục 3.2 · Khám phá & làm sạch", '3 Phát Hiện Khi <span class="blue">Kiểm Toán</span> Dữ Liệu', "Nguyễn Đức Duy Tân")
        + f"""
        <div class="split-38-62">
          <ul class="cat-bullets">
            <li><strong>Bất đồng nhãn 43,84%:</strong> Bỏ <code>search_position</code> nhiễu, chuẩn hóa vai trò từ <code>job_title</code>.</li>
            <li><strong>Trùng lặp 27,57%:</strong> Nhiều tin trùng tiêu đề–công ty; top tài khoản đăng 732 tin.</li>
            <li><strong>Nhiễu scrape:</strong> Xóa <code>Show more/less</code> ở 12.206 mô tả &amp; khử kỹ năng lặp.</li>
          </ul>
          <div class="fig-frame">
            <img src="{fig_uri('01_collection_exploration__fig2.png')}" alt="Biểu đồ khám phá" />
            <div class="fig-cap">Cấp bậc theo quốc gia, sai lệch vai trò, top công ty &amp; top 15 kỹ năng</div>
          </div>
        </div>
        """,
    ))

    # Slide 4: 3.3 Table of Contents Circle-Badge Grid (Page 3 archetype)
    slides.append(slide_shell(
        4, total, 3,
        header_block("Mục 3.3 · Phân công nhóm", '<span class="blue">6 Câu Hỏi</span> Nghiên Cứu', "Nguyễn Đức Duy Tân", center=True)
        + """
        <div class="toc-grid">
          <div class="toc-item">
            <div class="circle-num">01</div>
            <div><div class="toc-title">Kỹ năng mềm theo vai trò</div><div class="toc-sub">Phúc · Non-ML (D1, D3–D6)</div></div>
          </div>
          <div class="toc-item">
            <div class="circle-num">04</div>
            <div><div class="toc-title">5 công nghệ &amp; Python vs R</div><div class="toc-sub">Tân · Non-ML (D1, D3–D6)</div></div>
          </div>
          <div class="toc-item">
            <div class="circle-num">02</div>
            <div><div class="toc-title">Dự đoán vai trò từ kỹ năng</div><div class="toc-sub">Phúc · ML Multiclass (SVM)</div></div>
          </div>
          <div class="toc-item">
            <div class="circle-num">05</div>
            <div><div class="toc-title">Độ dài, TTR &amp; số kỹ năng</div><div class="toc-sub">Tuấn · Non-ML (D1, D3–D6)</div></div>
          </div>
          <div class="toc-item">
            <div class="circle-num">03</div>
            <div><div class="toc-title">Số kỹ năng theo cấp bậc</div><div class="toc-sub">Tân · Non-ML (D1, D3–D5)</div></div>
          </div>
          <div class="toc-item">
            <div class="circle-num">06</div>
            <div><div class="toc-title">Dự đoán cấp bậc công việc</div><div class="toc-sub">Tuấn · ML Binary (Random Forest)</div></div>
          </div>
        </div>
        """,
    ))

    # Slide 5: Q1 Split + Stat Pills (Page 6 archetype)
    slides.append(slide_shell(
        5, total, 4,
        header_block("Q1 · Non-ML", 'Kỹ Năng Mềm: <span class="blue">Analyst</span> Cao Nhất', "Võ Hoàng Phúc")
        + f"""
        <div class="split-38-62">
          <div style="display:flex; flex-direction:column; gap:12px;">
            <div class="stat-pill stat-pill--blue"><span class="lbl">Data Analyst</span><span class="val val-blue">5,07%</span></div>
            <div class="stat-pill"><span class="lbl">Data Scientist</span><span class="val">3,82%</span></div>
            <div class="stat-pill"><span class="lbl">Data Engineer</span><span class="val">1,83%</span></div>
            <ul class="cat-bullets" style="margin-top:6px;">
              <li>Khác biệt có ý nghĩa (<code>p_Holm = 0,0015</code>).</li>
              <li>Giữ vững qua 3 kiểm tra độ bền (đảo ở Úc, n=121).</li>
            </ul>
          </div>
          <div class="fig-frame">
            <img src="{fig_uri('02_analysis_q1_soft_skills_by_role__fig1.png')}" alt="Q1 Kỹ năng mềm" />
            <div class="fig-cap">Trung bình &amp; CI bootstrap 95% theo 1.924 công ty (n = 4.821)</div>
          </div>
        </div>
        """,
    ))

    # Slide 6: Q2 ML Split + Confusion Matrix (Page 6 archetype)
    slides.append(slide_shell(
        6, total, 5,
        header_block("Q2 · Machine Learning", 'Dự Đoán Vai Trò Đạt <span class="blue">Macro-F1 = 0,859</span>', "Võ Hoàng Phúc")
        + f"""
        <div class="split-38-62">
          <div style="display:flex; flex-direction:column; gap:16px;">
            <div class="stage-card stage-card--blue">
              <div class="stage-pill">Linear SVM · 385 công ty test</div>
              <div class="stage-val">0,859 Macro-F1</div>
              <div class="stage-sub">Baseline đa số: 0,223 · Accuracy: 87,4%</div>
            </div>
            <ul class="cat-bullets">
              <li>Chỉ dùng <code>job_skills</code>, khử 10 bộ trùng, chia theo công ty.</li>
              <li>DA &amp; DE đạt F1 ~0,89; DS đạt 0,79.</li>
              <li>Nhầm nhiều nhất: <strong>DA ↔ DS</strong> (48 lỗi, 8,6%).</li>
            </ul>
          </div>
          <div class="fig-frame">
            <img src="{fig_uri('03_ml_q2_predict_job_role__fig2.png')}" alt="Q2 Ma trận nhầm lẫn" />
            <div class="fig-cap">Ma trận nhầm lẫn trên 796 tin từ các công ty chưa từng thấy</div>
          </div>
        </div>
        """,
    ))

    # Slide 7: Q2 Interpretation (Chart + 3-column circles)
    slides.append(slide_shell(
        7, total, 0,
        header_block("Q2 · Diễn giải mô hình", 'Kỹ Năng Phân Biệt Từng <span class="blue">Vai Trò</span>', "Võ Hoàng Phúc")
        + f"""
        <div class="body">
          <div class="fig-frame" style="flex: 1.55;">
            <img src="{fig_uri('03_ml_q2_predict_job_role__fig3.png')}" alt="Q2 Hệ số Linear SVM" />
          </div>
          <div class="cols-3">
            <div class="stage-card">
              <div class="stage-pill">Data Analyst</div>
              <div style="font-size:17px; font-weight:700;"><code>data analysis</code> · <code>tableau</code> · <code>excel</code></div>
            </div>
            <div class="stage-card">
              <div class="stage-pill">Data Engineer</div>
              <div style="font-size:17px; font-weight:700;"><code>data pipelines</code> · <code>etl</code> · <code>snowflake</code></div>
            </div>
            <div class="stage-card stage-card--blue">
              <div class="stage-pill">Data Scientist</div>
              <div style="font-size:17px; font-weight:700;"><code>machine learning</code> · <code>nlp</code> · <code>r</code></div>
            </div>
          </div>
        </div>
        """,
    ))

    # Slide 8: Q3 Split + CI Chart (Page 6 archetype)
    slides.append(slide_shell(
        8, total, 1,
        header_block("Q3 · Non-ML", 'Chênh Lệch Cấp Bậc Chỉ Rõ Ở <span class="blue">Data Analyst</span>', "Nguyễn Đức Duy Tân")
        + f"""
        <div class="split-38-62">
          <div style="display:flex; flex-direction:column; gap:16px;">
            <div class="stage-card stage-card--blue">
              <div class="stage-pill">Data Analyst (Mid − Associate)</div>
              <div class="stage-val">+2,52 mục/tin</div>
              <div class="stage-sub">CI [+1,16; +4,09] · Cohen's d = 0,235</div>
            </div>
            <ul class="cat-bullets">
              <li><strong>Toàn mẫu (12.212 tin):</strong> +1,27 mục nhưng CI chứa 0.</li>
              <li><strong>DS &amp; DE:</strong> Yêu cầu ~27 mục ngay từ bậc Associate.</li>
            </ul>
          </div>
          <div class="fig-frame">
            <img src="{fig_uri('02_analysis_q3_skill_count_by_seniority__fig2.png')}" alt="Q3 Khoảng tin cậy" />
            <div class="fig-cap">Chênh lệch Mid senior − Associate &amp; CI 95% theo 3.946 công ty</div>
          </div>
        </div>
        """,
    ))

    # Slide 9: Q4 Tech Demand (KPI Pills + 2 Charts)
    slides.append(slide_shell(
        9, total, 2,
        header_block("Q4 · Non-ML", 'Ưu Thế Đồng Nhất Của <span class="blue">Python</span> So Với R', "Nguyễn Đức Duy Tân")
        + f"""
        <div class="body">
          <div class="stage-row">
            <div class="stage-card stage-card--blue">
              <div class="stage-pill">Toàn mẫu (n = 12.212)</div>
              <div class="stage-val">38,9% vs 12,5%</div>
              <div class="stage-sub">Python − R = +26,4 đpt (OR = 4,46)</div>
            </div>
            <div class="stage-card">
              <div class="stage-pill">Kiểm soát tầng</div>
              <div class="stage-val">9/9 &amp; 12/12 ô</div>
              <div class="stage-sub">Python thắng ở mọi vai trò &amp; quốc gia</div>
            </div>
            <div class="stage-card">
              <div class="stage-pill">Bỏ công ty &gt;100 tin</div>
              <div class="stage-val">42,4 → 22,4 đpt</div>
              <div class="stage-sub">Độ nhạy nhóm Large (≥50 tin)</div>
            </div>
          </div>
          <div class="cols-2">
            <div class="fig-frame">
              <img src="{fig_uri('02_analysis_q4_technology_demand_by_posting_volume__fig1.png')}" alt="Q4 5 công nghệ" />
              <div class="fig-cap">Large chuộng Python (56,4%); Small cân bằng SQL &amp; Power BI</div>
            </div>
            <div class="fig-frame">
              <img src="{fig_uri('02_analysis_q4_technology_demand_by_posting_volume__fig2.png')}" alt="Q4 Python trừ R" />
              <div class="fig-cap">Hiệu Python − R: mạnh nhất ở DE (+68,9 đpt)</div>
            </div>
          </div>
        </div>
        """,
    ))

    # Slide 10: Q5 Surprise (Chart + 3-stage progression Page 14)
    slides.append(slide_shell(
        10, total, 3,
        header_block("Q5 · Phát hiện bất ngờ nhất", 'Ảo Giác <span class="blue">TTR</span> Biến Mất Khi Xét Độ Dài', "Nguyễn Lê Anh Tuấn")
        + f"""
        <div class="body">
          <div class="fig-frame" style="flex: 1.55;">
            <img src="{fig_uri('02_analysis_q5_description_length_vocabulary_and_skill_count__fig1.png')}" alt="Q5 Độ dài và TTR" />
          </div>
          <div class="stage-row">
            <div class="stage-card">
              <div class="stage-pill">1. Tương quan thô</div>
              <div class="stage-val">−0,376</div>
              <div class="stage-sub">Nhiễu do độ dài (r_s = −0,829)</div>
            </div>
            <div class="stage-card stage-card--blue">
              <div class="stage-pill">2. Xét độ dài (Partial)</div>
              <div class="stage-val">−0,011</div>
              <div class="stage-sub">CI [−0,047; +0,024] (chứa 0)</div>
            </div>
            <div class="stage-card">
              <div class="stage-pill">3. Cửa sổ 100 token đầu</div>
              <div class="stage-val">+0,003</div>
              <div class="stage-sub">Cùng 11.940 tin (toàn văn −0,340)</div>
            </div>
          </div>
        </div>
        """,
    ))

    # Slide 11: Q6 ML (3 Cards + Confusion Matrix)
    slides.append(slide_shell(
        11, total, 4,
        header_block("Q6 · Machine Learning", 'Dự Đoán Cấp Bậc: <span class="blue">Rủi Ro</span> Báo Nhầm Cao', "Nguyễn Lê Anh Tuấn")
        + f"""
        <div class="body">
          <div class="stage-row">
            <div class="stage-card">
              <div class="stage-pill">Lớp Associate (Test)</div>
              <div class="stage-val">9,51%</div>
              <div class="stage-sub">269 / 2.829 tin (790 công ty mới)</div>
            </div>
            <div class="stage-card stage-card--blue">
              <div class="stage-pill">Random Forest</div>
              <div class="stage-val">0,533 Macro-F1</div>
              <div class="stage-sub">Baseline: 0,475 · LogReg: 0,503</div>
            </div>
            <div class="stage-card">
              <div class="stage-pill">Precision / Recall</div>
              <div class="stage-val">15,8% / 43,5%</div>
              <div class="stage-sub">AP = 0,162 (Baseline 0,095)</div>
            </div>
          </div>
          <div class="fig-frame" style="flex: 1.55;">
            <img src="{fig_uri('03_ml_q6_predict_job_seniority__fig1.png')}" alt="Q6 Ma trận nhầm lẫn" />
            <div class="fig-cap">Baseline đạt Accuracy 90,5% nhưng sót 100% Associate; Random Forest báo nhầm 622 ca Mid senior</div>
          </div>
        </div>
        """,
    ))

    # Slide 12: Q6 Interpretation (Chart + 2-column Circle Icons Page 7 archetype)
    slides.append(slide_shell(
        12, total, 5,
        header_block("Q6 · Diễn giải & Lỗi", 'Tín Hiệu Kỹ Năng & <span class="blue">Khuyến Nghị</span> Thực Tế', "Nguyễn Lê Anh Tuấn")
        + f"""
        <div class="body">
          <div class="fig-frame" style="flex: 1.28;">
            <img src="{fig_uri('03_ml_q6_predict_job_seniority__fig3.png')}" alt="Q6 Permutation importance" />
          </div>
          <div class="cols-2" style="flex: 0.72; align-items:center;">
            <div style="text-align:center; padding: 0 12px;">
              <div class="circle-icon" style="width:56px;height:56px;margin-bottom:8px;">{icon_svg("warn")}</div>
              <div style="font-size:19px; font-weight:800;">Bẫy nhãn kỹ năng</div>
              <div style="font-size:16px; font-weight:600; color:#334155;"><code>data entry</code> &amp; <code>attention to detail</code> kéo nhầm tin <em>Senior Data Entry</em>.</div>
            </div>
            <div style="text-align:center; padding: 0 12px;">
              <div class="circle-icon" style="width:56px;height:56px;margin-bottom:8px;">{icon_svg("shield")}</div>
              <div style="font-size:19px; font-weight:800;">Không tự động gắn nhãn</div>
              <div style="font-size:16px; font-weight:600; color:#334155;">Chỉ dùng điểm số gợi ý tin nghi lệch nhãn cho kiểm duyệt viên.</div>
            </div>
          </div>
        </div>
        """,
    ))

    # Slide 13: 3.5 Summary Table (Page 16 comparison table archetype)
    slides.append(slide_shell(
        13, total, 0,
        header_block("Mục 3.5 · Tổng kết", '<span class="blue">5 Thông Điệp</span> Cốt Lõi', "Nguyễn Lê Anh Tuấn", center=True)
        + """
        <table class="sample-tbl">
          <tr>
            <td class="col-dark">01</td>
            <td class="col-tag">Q5 · Bất ngờ nhất</td>
            <td>Tương quan âm TTR–kỹ năng (<code>−0,376</code>) chỉ là ảo giác do độ dài (còn <span class="blue-hl">−0,011</span>).</td>
          </tr>
          <tr>
            <td class="col-dark">02</td>
            <td class="col-tag">Q1 · Kỹ năng mềm</td>
            <td>Data Analyst (<span class="blue-hl">5,07%</span>) &gt; Data Scientist (<code>3,82%</code>) &gt; Data Engineer (<code>1,83%</code>).</td>
          </tr>
          <tr>
            <td class="col-dark">03</td>
            <td class="col-tag">Q3 · Cấp bậc</td>
            <td>Mid senior chỉ đòi hỏi nhiều kỹ năng hơn rõ rệt ở Data Analyst (<span class="blue-hl">+2,52 mục/tin</span>).</td>
          </tr>
          <tr>
            <td class="col-dark">04</td>
            <td class="col-tag">Q4 · Python vs R</td>
            <td>Python dẫn trước đồng nhất 9/9 vai trò &amp; 12/12 quốc gia (<span class="blue-hl">+26,4 đpt</span>).</td>
          </tr>
          <tr>
            <td class="col-dark">05</td>
            <td class="col-tag">Q2 vs Q6 · ML</td>
            <td>Bộ kỹ năng dự đoán rất tốt <strong>vai trò</strong> (<span class="blue-hl">0,859</span>) nhưng yếu ở <strong>cấp bậc</strong> (<code>0,533</code>).</td>
          </tr>
        </table>
        """,
    ))

    # Slide 14: Future Work + Thanks (Page 20 archetype)
    slides.append(slide_shell(
        14, total, 1,
        f"""
        <div class="body" style="justify-content:space-between;">
          <div class="cols-3">
            <div class="stage-card">
              <div class="circle-icon" style="width:52px;height:52px;margin-bottom:6px;">{icon_svg("search")}</div>
              <div style="font-size:18px;font-weight:800;">Kiểm toán nhãn</div>
              <div style="font-size:14.5px;font-weight:600;color:#475569;">Rà vùng nhầm DA–DS &amp; Associate</div>
            </div>
            <div class="stage-card stage-card--blue">
              <div class="circle-icon" style="width:52px;height:52px;margin-bottom:6px;">{icon_svg("clock")}</div>
              <div style="font-size:18px;font-weight:800;">Dữ liệu đa thời điểm</div>
              <div style="font-size:14.5px;font-weight:600;color:#475569;">Mở rộng ngoài snapshot 01/2024</div>
            </div>
            <div class="stage-card">
              <div class="circle-icon" style="width:52px;height:52px;margin-bottom:6px;">{icon_svg("text")}</div>
              <div style="font-size:18px;font-weight:800;">Cửa sổ TTR cố định</div>
              <div style="font-size:14.5px;font-weight:600;color:#475569;">Đo nhiều đoạn 100 token dọc mô tả</div>
            </div>
          </div>

          <div style="display:grid; grid-template-columns: 0.72fr 1.28fr; align-items:center; gap:20px; flex:1;">
            <div style="max-height:245px;">{cartoon_cat_svg("Q&A!")}</div>
            <div style="text-align:center;">
              <div style="font-size:74px; font-weight:900; line-height:1; color:{INK};">Cảm ơn<span style="color:{BLUE};">!</span></div>
              <div style="font-size:22px; font-weight:700; color:#334155; margin-top:8px;">Nhóm sẵn sàng cho 10 phút Hỏi &amp; Đáp</div>
              <div class="dark-pill" style="font-size:15.5px; padding:10px 22px; margin-top:16px;">
                Phúc (24120123) · Tân (24120135) · Tuấn (24120153) · Nhật ký AI: LLM_USAGE.md
              </div>
            </div>
          </div>
        </div>
        """,
        show_footer=False,
    ))

    body = "\n".join(slides)
    return f"""<!DOCTYPE html>
<html lang="vi">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>CSC17104 Final Project - Slides</title>
  <style>
{render_css()}
  </style>
</head>
<body>
  <main class="deck">
{body}
  </main>
</body>
</html>
"""


def render_pdf_with_browser(browser_exe: str, html_path: Path, pdf_path: Path) -> None:
    """Render ``html_path`` to ``pdf_path`` via headless Chrome/Edge."""
    uri = html_path.resolve().as_uri()
    cmd = [
        browser_exe,
        "--headless=new",
        "--disable-gpu",
        "--no-pdf-header-footer",
        "--print-to-pdf-no-header",
        "--virtual-time-budget=3000",
        f"--print-to-pdf={pdf_path.resolve()}",
        uri,
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, check=False)
    if res.returncode != 0 or not pdf_path.is_file() or pdf_path.stat().st_size == 0:
        raise RuntimeError(
            f"Browser PDF export failed (code {res.returncode}).\n"
            f"STDERR: {res.stderr.strip()}"
        )


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate slides HTML, PDF, and optional PPTX from notebooks.")
    parser.add_argument(
        "--html-only",
        action="store_true",
        help="Only extract figures and write HTML without exporting slides.pdf.",
    )
    parser.add_argument(
        "--pptx",
        action="store_true",
        help="Also export an editable PowerPoint deck (slides.pptx) using python-pptx.",
    )
    parser.add_argument(
        "--pptx-only",
        action="store_true",
        help="Extract figures and export only slides.pptx without regenerating HTML/PDF.",
    )
    args = parser.parse_args()

    extracted = extract_notebook_figures(NOTEBOOKS_DIR, FIGURES_DIR)
    print(f"Extracted {len(extracted)} figures to {FIGURES_DIR}")

    if args.pptx or args.pptx_only:
        from pptx_exporter import export_pptx

        bg_png = SLIDES_DIR / "doodle_bg.png"
        export_pptx(FIGURES_DIR, PPTX_PATH, bg_png)
        print(f"Exported PowerPoint slides: {PPTX_PATH} ({PPTX_PATH.stat().st_size:,} bytes)")
        if args.pptx_only:
            return

    SLIDES_DIR.mkdir(parents=True, exist_ok=True)
    HTML_PATH.write_text(build_slides_html(), encoding="utf-8")
    print(f"Wrote HTML slide deck: {HTML_PATH}")

    if args.html_only:
        return

    browser = find_browser_executable()
    if browser is None:
        raise SystemExit(
            "Could not find Chrome or Edge for PDF export. "
            "Open data/processed/slides/slides.html in a browser and Print to PDF."
        )

    render_pdf_with_browser(browser, HTML_PATH, PDF_PATH)
    print(f"Exported PDF slides: {PDF_PATH} ({PDF_PATH.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
