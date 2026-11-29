"""
Build a clean, presentation-first 16:9 slide deck (HTML + slides.pdf) for CSC17104.

Designed for live speaking (minimal on-slide text, large typography, prominent
charts) paired with speaker notes in ``PRESENTATION_SCRIPT.md``.

This script:
1. Extracts PNG chart outputs embedded in ``notebooks/*.ipynb`` into
   ``data/processed/figures/slides/``.
2. Generates a 14-slide HTML presentation at ``data/processed/slides/slides.html``.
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
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
NOTEBOOKS_DIR = ROOT_DIR / "notebooks"
FIGURES_DIR = ROOT_DIR / "data" / "processed" / "figures" / "slides"
SLIDES_DIR = ROOT_DIR / "data" / "processed" / "slides"
HTML_PATH = SLIDES_DIR / "slides.html"
PDF_PATH = ROOT_DIR / "slides.pdf"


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


def render_css() -> str:
    """Return the CSS stylesheet for a minimal, high-readability 16:9 slide deck."""
    return """
    @page {
      size: 13.333in 7.5in;
      margin: 0;
    }
    * {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }
    html, body {
      background: #e2e8f0;
      font-family: "Segoe UI", "Inter", Arial, sans-serif;
      color: #0f172a;
      -webkit-print-color-adjust: exact;
      print-color-adjust: exact;
    }
    .deck {
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 18px;
      padding: 18px 0;
    }
    .slide {
      width: 13.333in;
      height: 7.5in;
      background: #ffffff;
      position: relative;
      overflow: hidden;
      display: flex;
      flex-direction: column;
      padding: 0.44in 0.58in 0.52in 0.58in;
      box-shadow: 0 8px 28px rgba(15, 23, 42, 0.14);
      page-break-after: always;
      break-after: page;
    }
    .slide:last-child {
      page-break-after: auto;
      break-after: auto;
    }
    @media print {
      html, body { background: #ffffff; }
      .deck { gap: 0; padding: 0; display: block; }
      .slide { box-shadow: none; margin: 0; }
    }

    /* Cover Slide */
    .slide--cover {
      background: linear-gradient(135deg, #0b1f3a 0%, #13315c 60%, #0f4c5c 100%);
      color: #f8fafc;
      justify-content: space-between;
      padding: 0.62in 0.74in;
    }
    .cover-badge {
      display: inline-block;
      background: rgba(20, 184, 166, 0.2);
      border: 1px solid rgba(45, 212, 191, 0.5);
      color: #5eead4;
      padding: 7px 16px;
      border-radius: 999px;
      font-size: 15px;
      font-weight: 700;
      letter-spacing: 0.04em;
    }
    .cover-title {
      font-size: 46px;
      line-height: 1.15;
      font-weight: 800;
      margin-top: 22px;
      color: #ffffff;
      max-width: 10.8in;
    }
    .cover-subtitle {
      font-size: 22px;
      color: #cbd5e1;
      margin-top: 16px;
      line-height: 1.4;
    }
    .cover-grid {
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 20px;
    }
    .cover-card {
      background: rgba(255, 255, 255, 0.09);
      border: 1px solid rgba(255, 255, 255, 0.18);
      border-radius: 14px;
      padding: 20px 22px;
    }
    .cover-card .name { font-size: 21px; font-weight: 700; color: #ffffff; }
    .cover-card .sid { font-size: 16px; color: #5eead4; font-weight: 700; margin-top: 4px; }
    .cover-card .role { font-size: 16px; color: #e2e8f0; margin-top: 10px; line-height: 1.35; }
    .cover-meta {
      display: flex;
      justify-content: space-between;
      border-top: 1px solid rgba(255, 255, 255, 0.2);
      padding-top: 16px;
      font-size: 16px;
      color: #cbd5e1;
    }

    /* Header & Footer */
    .slide-header {
      display: flex;
      justify-content: space-between;
      align-items: center;
      border-bottom: 2px solid #e2e8f0;
      padding-bottom: 12px;
      margin-bottom: 18px;
      flex-shrink: 0;
    }
    .header-left .kicker {
      font-size: 13.5px;
      font-weight: 800;
      text-transform: uppercase;
      letter-spacing: 0.06em;
      color: #0d9488;
      margin-bottom: 4px;
    }
    .header-left h1 {
      font-size: 28px;
      font-weight: 800;
      color: #0f2744;
      line-height: 1.15;
    }
    .speaker-pill {
      background: #eff6ff;
      border: 1px solid #bfdbfe;
      color: #1e3a8a;
      font-size: 14.5px;
      font-weight: 700;
      padding: 7px 16px;
      border-radius: 999px;
      white-space: nowrap;
    }
    .slide-footer {
      position: absolute;
      bottom: 14px;
      left: 0.58in;
      right: 0.58in;
      display: flex;
      justify-content: space-between;
      font-size: 12.5px;
      color: #64748b;
      border-top: 1px solid #f1f5f9;
      padding-top: 6px;
    }

    /* Layout Primitives */
    .content {
      flex: 1;
      min-height: 0;
      display: flex;
      flex-direction: column;
      gap: 18px;
    }
    .cols-2 {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 22px;
      flex: 1;
      min-height: 0;
    }
    .cols-35-65 {
      display: grid;
      grid-template-columns: 0.72fr 1.28fr;
      gap: 24px;
      flex: 1;
      min-height: 0;
    }
    .cols-3 {
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 18px;
    }
    .cols-3-2row {
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      grid-template-rows: 1fr 1fr;
      gap: 16px;
      flex: 1;
      min-height: 0;
    }

    /* Big KPI & Cards */
    .kpi-card {
      background: #f8fafc;
      border: 1px solid #cbd5e1;
      border-top: 5px solid #0d9488;
      border-radius: 12px;
      padding: 18px 20px;
      display: flex;
      flex-direction: column;
      justify-content: center;
    }
    .kpi-card--navy { border-top-color: #0f2744; }
    .kpi-card--amber { border-top-color: #d97706; }
    .kpi-lbl {
      font-size: 15px;
      font-weight: 700;
      color: #0d9488;
      margin-bottom: 6px;
    }
    .kpi-card--navy .kpi-lbl { color: #1e3a8a; }
    .kpi-card--amber .kpi-lbl { color: #b45309; }
    .kpi-val {
      font-size: 40px;
      font-weight: 800;
      color: #0f2744;
      line-height: 1.1;
    }
    .kpi-val--sm {
      font-size: 28px;
    }
    .kpi-sub {
      font-size: 16px;
      color: #475569;
      margin-top: 6px;
      line-height: 1.3;
    }

    .card {
      background: #f8fafc;
      border: 1px solid #e2e8f0;
      border-radius: 12px;
      padding: 18px 20px;
      display: flex;
      flex-direction: column;
      justify-content: center;
      gap: 10px;
    }
    .card--accent {
      background: #f0fdfa;
      border: 1px solid #99f6e4;
    }
    .card--warn {
      background: #fffbeb;
      border: 1px solid #fde68a;
    }
    .card--navy {
      background: #0f2744;
      border: 1px solid #0f2744;
      color: #ffffff;
    }
    .card-title {
      font-size: 18px;
      font-weight: 800;
      color: #0f2744;
    }
    .card--navy .card-title { color: #5eead4; }

    ul.big-bullets {
      list-style: none;
      display: flex;
      flex-direction: column;
      gap: 12px;
    }
    ul.big-bullets li {
      position: relative;
      padding-left: 20px;
      font-size: 18.5px;
      line-height: 1.38;
      color: #1e293b;
    }
    ul.big-bullets li::before {
      content: "•";
      position: absolute;
      left: 0;
      top: -1px;
      color: #0d9488;
      font-weight: 900;
      font-size: 22px;
    }

    /* Compact Key-Stat Strip */
    .stat-row {
      display: flex;
      justify-content: space-between;
      align-items: baseline;
      padding: 12px 16px;
      background: #f8fafc;
      border: 1px solid #e2e8f0;
      border-radius: 10px;
    }
    .stat-row--hl {
      background: #f0fdfa;
      border-color: #5eead4;
    }
    .stat-row .lbl { font-size: 18px; font-weight: 700; color: #0f2744; }
    .stat-row .val { font-size: 24px; font-weight: 800; color: #0d9488; }
    .stat-row .sub { font-size: 14.5px; color: #475569; }

    /* Figure Box */
    .fig-box {
      background: #ffffff;
      border: 1px solid #cbd5e1;
      border-radius: 12px;
      padding: 12px 14px;
      gap: 6px;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      min-height: 0;
      flex: 1;
      overflow: hidden;
    }
    .fig-box img {
      max-width: 100%;
      max-height: calc(100% - 24px);
      object-fit: contain;
      display: block;
    }
    .fig-cap {
      font-size: 14px;
      font-weight: 600;
      color: #475569;
      margin-top: 6px;
      text-align: center;
      flex-shrink: 0;
    }

    /* Tags & Summary List */
    .q-head {
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 4px;
    }
    .q-code { font-size: 22px; font-weight: 800; color: #0f2744; }
    .tag {
      font-size: 13px;
      font-weight: 700;
      padding: 3px 10px;
      border-radius: 999px;
    }
    .tag--ml { background: #dbeafe; color: #1d4ed8; }
    .tag--nonml { background: #ccfbf1; color: #0f766e; }
    .q-text { font-size: 17.5px; font-weight: 600; color: #1e293b; line-height: 1.35; }
    .q-owner { font-size: 14.5px; color: #64748b; margin-top: auto; font-weight: 600; }

    .finding-row {
      display: flex;
      align-items: center;
      gap: 20px;
      background: #f8fafc;
      border: 1px solid #e2e8f0;
      border-radius: 12px;
      padding: 13px 20px;
    }
    .finding-row--hl {
      background: #f0fdfa;
      border-color: #99f6e4;
    }
    .finding-num {
      font-size: 26px;
      font-weight: 800;
      color: #0d9488;
      min-width: 44px;
    }
    .finding-text {
      font-size: 19px;
      line-height: 1.35;
      color: #0f172a;
    }
    code {
      font-family: Consolas, monospace;
      background: #e2e8f0;
      color: #0f172a;
      padding: 1px 6px;
      border-radius: 4px;
      font-size: 0.9em;
    }
    .card--navy code {
      background: rgba(255, 255, 255, 0.16);
      color: #5eead4;
    }
    """


def header_html(kicker: str, title: str, speaker: str) -> str:
    return (
        f'<div class="slide-header">'
        f'  <div class="header-left">'
        f'    <div class="kicker">{html.escape(kicker)}</div>'
        f'    <h1>{html.escape(title)}</h1>'
        f'  </div>'
        f'  <div class="speaker-pill">{html.escape(speaker)}</div>'
        f'</div>'
    )


def footer_html(slide_no: int, total: int) -> str:
    return (
        f'<div class="slide-footer">'
        f'  <span>CSC17104 · LinkedIn Data Science Job Postings (2024)</span>'
        f'  <span>Slide {slide_no} / {total}</span>'
        f'</div>'
    )


def build_slides_html() -> str:
    """Assemble the clean, presentation-first 14-slide HTML document."""
    total = 14
    slides: list[str] = []

    # Slide 1: Cover
    slides.append("""
    <section class="slide slide--cover">
      <div>
        <span class="cover-badge">CSC17104 · ĐỒ ÁN CUỐI KỲ · LẬP TRÌNH CHO KHOA HỌC DỮ LIỆU</span>
        <div class="cover-title">Khảo Sát Nhu Cầu Kỹ Năng &amp; Cơ Hội Việc Làm Ngành Khoa Học Dữ Liệu</div>
        <div class="cover-subtitle">
          Phân tích thực chứng &amp; Machine Learning trên <strong>12.217 tin tuyển dụng LinkedIn (2024)</strong>
        </div>
      </div>

      <div class="cover-grid">
        <div class="cover-card">
          <div class="name">Võ Hoàng Phúc</div>
          <div class="sid">24120123</div>
          <div class="role">Thu thập dữ liệu · Q1 · Q2 (ML)</div>
        </div>
        <div class="cover-card">
          <div class="name">Nguyễn Đức Duy Tân</div>
          <div class="sid">24120135</div>
          <div class="role">Khám phá dữ liệu · Q3 · Q4</div>
        </div>
        <div class="cover-card">
          <div class="name">Nguyễn Lê Anh Tuấn</div>
          <div class="sid">24120153</div>
          <div class="role">Q5 · Q6 (ML) · Tổng kết</div>
        </div>
      </div>

      <div class="cover-meta">
        <span>Dataset: Kaggle (asaniczka, ODC-By 1.0) · 12–17/01/2024</span>
        <span>Trình bày: 15 phút · Q&amp;A: 10 phút</span>
      </div>
    </section>
    """)

    # Slide 2: 3.1 Data Collection
    slides.append(f"""
    <section class="slide">
      {header_html("Mục 3.1 · Thu thập dữ liệu", "Bối Cảnh & Thiên Lệch Của Bộ Dữ Liệu", "Võ Hoàng Phúc")}
      <div class="content">
        <div class="cols-3" style="flex: 1;">
          <div class="kpi-card">
            <div class="kpi-lbl">Quy mô dữ liệu</div>
            <div class="kpi-val">12.217 tin</div>
            <div class="kpi-sub">3 bảng khớp 1–1 qua <code>job_link</code><br/>3.947 công ty phân biệt</div>
          </div>
          <div class="kpi-card kpi-card--navy">
            <div class="kpi-lbl">Thiên lệch địa lý</div>
            <div class="kpi-val">84,24% Mỹ</div>
            <div class="kpi-sub">Anh 8,1% · Canada 5,2% · Úc 2,5%<br/>99,76% tin gắn nhãn Onsite</div>
          </div>
          <div class="kpi-card kpi-card--amber">
            <div class="kpi-lbl">Mất cân bằng cấp bậc</div>
            <div class="kpi-val">89,38% Mid</div>
            <div class="kpi-sub">Associate chỉ chiếm 10,62%<br/>(1.298 tin toàn mẫu)</div>
          </div>
        </div>

        <div class="cols-2" style="flex: 0.55;">
          <div class="card card--accent">
            <div class="card-title">Nguồn dữ liệu minh bạch</div>
            <div style="font-size:18px; color:#1e293b;">Kaggle <em>asaniczka</em> (v2, ODC-By 1.0) · Snapshot LinkedIn 12–17/01/2024.</div>
          </div>
          <div class="card card--warn">
            <div class="card-title">Hệ quả phương pháp</div>
            <div style="font-size:18px; color:#1e293b;">Phải <strong>phân tầng</strong> &amp; xử lý theo <strong>cụm công ty</strong> (Bootstrap &amp; GroupSplit).</div>
          </div>
        </div>
      </div>
      {footer_html(2, total)}
    </section>
    """)

    # Slide 3: 3.2 Exploration
    slides.append(f"""
    <section class="slide">
      {header_html("Mục 3.2 · Khám phá & Làm sạch", "3 Phát Hiện Trọng Tâm Khi Kiểm Toán Dữ Liệu", "Nguyễn Đức Duy Tân")}
      <div class="content">
        <div class="cols-35-65">
          <div style="display:flex; flex-direction:column; gap:14px; justify-content:center;">
            <div class="card card--warn">
              <div class="card-title">1. Bất đồng nhãn 43,84%</div>
              <div style="font-size:18px; line-height:1.35;"><code>search_position</code> nhiễu (vd: <em>Agricultural-Research Engineer</em>) → chuẩn hóa vai trò từ <code>job_title</code>.</div>
            </div>
            <div class="card">
              <div class="card-title">2. Trùng lặp &amp; Cụm công ty</div>
              <div style="font-size:18px; line-height:1.35;"><strong>27,57%</strong> trùng (tiêu đề, công ty); top đơn vị đăng tới 732 tin.</div>
            </div>
            <div class="card card--accent">
              <div class="card-title">3. Làm sạch nhiễu scrape</div>
              <div style="font-size:18px; line-height:1.35;">Xóa <code>Show more/less</code> ở <strong>12.206</strong> mô tả; khử kỹ năng lặp trong từng tin.</div>
            </div>
          </div>
          <div class="fig-box">
            <img src="{fig_uri('01_collection_exploration__fig2.png')}" alt="Biểu đồ khám phá dữ liệu" />
            <div class="fig-cap">Cấp bậc theo quốc gia, sai lệch nhãn vai trò, top công ty &amp; top 15 kỹ năng</div>
          </div>
        </div>
      </div>
      {footer_html(3, total)}
    </section>
    """)

    # Slide 4: 6 Questions Map
    slides.append(f"""
    <section class="slide">
      {header_html("Mục 3.3 · Hệ thống nghiên cứu", "6 Câu Hỏi Nghiên Cứu & Phân Công Nhóm", "Nguyễn Đức Duy Tân")}
      <div class="content">
        <div class="cols-3-2row">
          <div class="card">
            <div class="q-head"><span class="q-code">Q1</span><span class="tag tag--nonml">Non-ML</span></div>
            <div class="q-text">Tỷ trọng kỹ năng mềm giữa DA, DS, DE và theo quốc gia, cấp bậc</div>
            <div class="q-owner">Phúc · D1, D3, D4, D5, D6</div>
          </div>
          <div class="card">
            <div class="q-head"><span class="q-code">Q3</span><span class="tag tag--nonml">Non-ML</span></div>
            <div class="q-text">Chênh lệch số lượng kỹ năng Mid senior vs Associate theo vai trò</div>
            <div class="q-owner">Tân · D1, D3, D4, D5</div>
          </div>
          <div class="card">
            <div class="q-head"><span class="q-code">Q5</span><span class="tag tag--nonml">Non-ML</span></div>
            <div class="q-text">Độ dài mô tả, đa dạng từ vựng (TTR) &amp; số mục kỹ năng</div>
            <div class="q-owner">Tuấn · D1, D3, D4, D5, D6</div>
          </div>
          <div class="card card--accent">
            <div class="q-head"><span class="q-code">Q2</span><span class="tag tag--ml">ML · Multiclass</span></div>
            <div class="q-text">Dự đoán vai trò từ bộ kỹ năng &amp; phân tích cặp dễ nhầm</div>
            <div class="q-owner">Phúc · TF-IDF + Linear SVM</div>
          </div>
          <div class="card">
            <div class="q-head"><span class="q-code">Q4</span><span class="tag tag--nonml">Non-ML</span></div>
            <div class="q-text">Nhu cầu 5 công nghệ &amp; ưu thế Python vs R theo phân khúc công ty</div>
            <div class="q-owner">Tân · D1, D3, D4, D5, D6</div>
          </div>
          <div class="card card--accent">
            <div class="q-head"><span class="q-code">Q6</span><span class="tag tag--ml">ML · Binary</span></div>
            <div class="q-text">Dự đoán cấp bậc Mid senior vs Associate &amp; giới hạn thực tế</div>
            <div class="q-owner">Tuấn · Random Forest + Permutation</div>
          </div>
        </div>
      </div>
      {footer_html(4, total)}
    </section>
    """)

    # Slide 5: Q1
    slides.append(f"""
    <section class="slide">
      {header_html("Q1 · Non-ML", "Tỷ Trọng Kỹ Năng Mềm: Analyst Cao Nhất, Engineer Thấp Nhất", "Võ Hoàng Phúc")}
      <div class="content">
        <div class="cols-35-65">
          <div style="display:flex; flex-direction:column; gap:12px; justify-content:center;">
            <div class="stat-row stat-row--hl">
              <div><div class="lbl">Data Analyst</div><div class="sub">51,3% tin có ≥1 mềm</div></div>
              <div class="val">5,07%</div>
            </div>
            <div class="stat-row">
              <div><div class="lbl">Data Scientist</div><div class="sub">41,7% tin có ≥1 mềm</div></div>
              <div class="val">3,82%</div>
            </div>
            <div class="stat-row">
              <div><div class="lbl">Data Engineer</div><div class="sub">23,2% tin có ≥1 mềm</div></div>
              <div class="val">1,83%</div>
            </div>
            <div class="card" style="margin-top:4px;">
              <ul class="big-bullets">
                <li>Chênh lệch đều có ý nghĩa (<code>p_Holm = 0,0015</code>).</li>
                <li>Giữ vững thứ hạng qua <strong>3 kiểm tra độ bền</strong> (chỉ đảo ở Úc với n=121).</li>
              </ul>
            </div>
          </div>
          <div class="fig-box">
            <img src="{fig_uri('02_analysis_q1_soft_skills_by_role__fig1.png')}" alt="Q1 Tỷ lệ kỹ năng mềm" />
            <div class="fig-cap">Trung bình &amp; CI bootstrap 95% theo 1.924 công ty (n = 4.821 tin)</div>
          </div>
        </div>
      </div>
      {footer_html(5, total)}
    </section>
    """)

    # Slide 6: Q2 ML
    slides.append(f"""
    <section class="slide">
      {header_html("Q2 · Machine Learning", "Dự Đoán Vai Trò Từ Bộ Kỹ Năng Đạt Macro-F1 = 0,859", "Võ Hoàng Phúc")}
      <div class="content">
        <div class="cols-35-65">
          <div style="display:flex; flex-direction:column; gap:14px; justify-content:center;">
            <div class="kpi-card">
              <div class="kpi-lbl">Linear SVM (Test 385 công ty mới)</div>
              <div class="kpi-val">Macro-F1: 0,859</div>
              <div class="kpi-sub">Baseline đa số: 0,223 · Accuracy: 87,4%</div>
            </div>
            <div class="card">
              <ul class="big-bullets">
                <li><strong>Chống rò rỉ:</strong> Chỉ dùng <code>job_skills</code>, khử 10 bộ trùng, chia theo công ty (4.811 tin).</li>
                <li><strong>DA &amp; DE rõ nét:</strong> F1 đạt ~0,89; DS đạt 0,79.</li>
                <li><strong>Nhầm nhiều nhất:</strong> <strong>DA ↔ DS</strong> (48 lỗi hai chiều, 8,6%).</li>
              </ul>
            </div>
          </div>
          <div class="fig-box">
            <img src="{fig_uri('03_ml_q2_predict_job_role__fig2.png')}" alt="Q2 Ma trận nhầm lẫn" />
            <div class="fig-cap">Ma trận nhầm lẫn trên 796 tin test từ các công ty chưa thấy</div>
          </div>
        </div>
      </div>
      {footer_html(6, total)}
    </section>
    """)

    # Slide 7: Q2 Interpretation
    slides.append(f"""
    <section class="slide">
      {header_html("Q2 · Diễn giải mô hình", "Kỹ Năng Phân Biệt Rõ Nhất Cho Từng Vai Trò", "Võ Hoàng Phúc")}
      <div class="content">
        <div class="fig-box" style="flex: 1.8;">
          <img src="{fig_uri('03_ml_q2_predict_job_role__fig3.png')}" alt="Q2 Hệ số Linear SVM" />
        </div>
        <div class="cols-3">
          <div class="card">
            <div class="card-title">Data Analyst</div>
            <div style="font-size:17.5px;"><code>data analysis</code> · <code>tableau</code> · <code>excel</code> · <code>power bi</code></div>
          </div>
          <div class="card">
            <div class="card-title">Data Engineer</div>
            <div style="font-size:17.5px;"><code>data pipelines</code> · <code>warehousing</code> · <code>etl</code> · <code>snowflake</code></div>
          </div>
          <div class="card card--accent">
            <div class="card-title">Data Scientist &amp; Ứng dụng</div>
            <div style="font-size:17.5px;"><code>machine learning</code> · <code>nlp</code> · <code>r</code> — gợi ý gắn thẻ, rà vùng biên DA–DS.</div>
          </div>
        </div>
      </div>
      {footer_html(7, total)}
    </section>
    """)

    # Slide 8: Q3
    slides.append(f"""
    <section class="slide">
      {header_html("Q3 · Non-ML", "Chênh Lệch Số Kỹ Năng Theo Cấp Bậc Chỉ Rõ Ở Data Analyst", "Nguyễn Đức Duy Tân")}
      <div class="content">
        <div class="cols-35-65">
          <div style="display:flex; flex-direction:column; gap:14px; justify-content:center;">
            <div class="kpi-card">
              <div class="kpi-lbl">Data Analyst (Mid − Associate)</div>
              <div class="kpi-val">+2,52 mục/tin</div>
              <div class="kpi-sub">CI [+1,16; +4,09] · Cohen's d = 0,235</div>
            </div>
            <div class="card">
              <ul class="big-bullets">
                <li><strong>Toàn mẫu (12.212 tin):</strong> +1,27 mục nhưng CI [−0,22; +2,93] chứa 0 (d = 0,101).</li>
                <li><strong>DS (−0,56) &amp; DE (−0,11):</strong> Đều yêu cầu ~27 mục ngay từ bậc Associate.</li>
              </ul>
            </div>
          </div>
          <div class="fig-box">
            <img src="{fig_uri('02_analysis_q3_skill_count_by_seniority__fig2.png')}" alt="Q3 Khoảng tin cậy chênh lệch" />
            <div class="fig-cap">Ước lượng chênh lệch Mid senior − Associate &amp; CI 95% theo 3.946 công ty</div>
          </div>
        </div>
      </div>
      {footer_html(8, total)}
    </section>
    """)

    # Slide 9: Q4
    slides.append(f"""
    <section class="slide">
      {header_html("Q4 · Non-ML", "Nhu Cầu 5 Công Nghệ & Ưu Thế Đồng Nhất Của Python", "Nguyễn Đức Duy Tân")}
      <div class="content">
        <div class="cols-3">
          <div class="kpi-card">
            <div class="kpi-lbl">Python vs R (n = 12.212)</div>
            <div class="kpi-val kpi-val--sm">38,9% vs 12,5%</div>
            <div class="kpi-sub">Chênh +26,4 đpt (OR = 4,46)</div>
          </div>
          <div class="kpi-card kpi-card--navy">
            <div class="kpi-lbl">Kiểm soát tầng</div>
            <div class="kpi-val kpi-val--sm">9/9 &amp; 12/12 ô</div>
            <div class="kpi-sub">Python &gt; R ở mọi vai trò &amp; quốc gia</div>
          </div>
          <div class="kpi-card kpi-card--amber">
            <div class="kpi-lbl">Độ nhạy nhóm Large</div>
            <div class="kpi-val kpi-val--sm">42,4 → 22,4 đpt</div>
            <div class="kpi-sub">Khi loại công ty đăng &gt;100 tin</div>
          </div>
        </div>

        <div class="cols-2">
          <div class="fig-box">
            <img src="{fig_uri('02_analysis_q4_technology_demand_by_posting_volume__fig1.png')}" alt="Q4 5 công nghệ theo phân khúc" />
            <div class="fig-cap">Large chuộng Python (56,4%); Small cân bằng SQL &amp; Power BI</div>
          </div>
          <div class="fig-box">
            <img src="{fig_uri('02_analysis_q4_technology_demand_by_posting_volume__fig2.png')}" alt="Q4 Hiệu Python trừ R" />
            <div class="fig-cap">Hiệu Python − R: cao nhất ở DE (+68,9 đpt), thấp nhất ở DA (+13,9 đpt)</div>
          </div>
        </div>
      </div>
      {footer_html(9, total)}
    </section>
    """)

    # Slide 10: Q5
    slides.append(f"""
    <section class="slide">
      {header_html("Q5 · Phát hiện bất ngờ nhất", "Ảo Giác Tương Quan TTR & Số Kỹ Năng Biến Mất Khi Xét Độ Dài", "Nguyễn Lê Anh Tuấn")}
      <div class="content">
        <div class="fig-box" style="flex: 1.75;">
          <img src="{fig_uri('02_analysis_q5_description_length_vocabulary_and_skill_count__fig1.png')}" alt="Q5 Độ dài mô tả và TTR" />
        </div>
        <div class="cols-3">
          <div class="kpi-card kpi-card--amber">
            <div class="kpi-lbl">Tương quan thô TTR–Kỹ năng</div>
            <div class="kpi-val kpi-val--sm">−0,376</div>
            <div class="kpi-sub">Do độ dài gây nhiễu (r_s = −0,829)</div>
          </div>
          <div class="kpi-card">
            <div class="kpi-lbl">Sau kiểm soát độ dài</div>
            <div class="kpi-val kpi-val--sm">−0,011</div>
            <div class="kpi-sub">CI [−0,047; +0,024] (chứa 0)</div>
          </div>
          <div class="kpi-card kpi-card--navy">
            <div class="kpi-lbl">Cửa sổ 100 token đầu</div>
            <div class="kpi-val kpi-val--sm">+0,003</div>
            <div class="kpi-sub">Cùng 11.940 tin (toàn văn −0,340)</div>
          </div>
        </div>
      </div>
      {footer_html(10, total)}
    </section>
    """)

    # Slide 11: Q6 ML
    slides.append(f"""
    <section class="slide">
      {header_html("Q6 · Machine Learning", "Dự Đoán Cấp Bậc: Mất Cân Bằng Nặng & Rủi Ro Báo Nhầm", "Nguyễn Lê Anh Tuấn")}
      <div class="content">
        <div class="cols-3">
          <div class="kpi-card kpi-card--amber">
            <div class="kpi-lbl">Lớp Associate (Test)</div>
            <div class="kpi-val kpi-val--sm">9,51% (269 tin)</div>
            <div class="kpi-sub">790 công ty giữ riêng để kiểm tra</div>
          </div>
          <div class="kpi-card kpi-card--navy">
            <div class="kpi-lbl">Random Forest</div>
            <div class="kpi-val kpi-val--sm">Macro-F1: 0,533</div>
            <div class="kpi-sub">Baseline: 0,475 · LogReg: 0,503</div>
          </div>
          <div class="kpi-card">
            <div class="kpi-lbl">Associate (Precision / Recall)</div>
            <div class="kpi-val kpi-val--sm">15,8% / 43,5%</div>
            <div class="kpi-sub">AP = 0,162 (Baseline 0,095)</div>
          </div>
        </div>

        <div class="fig-box" style="flex: 1.7;">
          <img src="{fig_uri('03_ml_q6_predict_job_seniority__fig1.png')}" alt="Q6 Ma trận nhầm lẫn" />
          <div class="fig-cap">Baseline đạt Accuracy 90,5% nhưng bỏ sót 100% Associate; Random Forest báo nhầm 622 ca Mid senior</div>
        </div>
      </div>
      {footer_html(11, total)}
    </section>
    """)

    # Slide 12: Q6 Interpretation
    slides.append(f"""
    <section class="slide">
      {header_html("Q6 · Diễn giải & Phân tích lỗi", "Tín Hiệu Kỹ Năng & Khuyến Nghị Không Tự Động Gán Nhãn", "Nguyễn Lê Anh Tuấn")}
      <div class="content">
        <div class="fig-box" style="flex: 1.75;">
          <img src="{fig_uri('03_ml_q6_predict_job_seniority__fig3.png')}" alt="Q6 Permutation importance" />
        </div>
        <div class="cols-2">
          <div class="card card--warn">
            <div class="card-title">Vì sao mô hình dễ nhầm?</div>
            <div style="font-size:18px; line-height:1.35;">Tín hiệu chính là kỹ năng (<code>data entry</code>, <code>attention to detail</code>) nên dễ báo nhầm tin <em>Senior Data Entry</em>.</div>
          </div>
          <div class="card card--navy">
            <div class="card-title">Khuyến nghị thực tế</div>
            <div style="font-size:18px; line-height:1.35;"><strong>Không tự động hóa gắn nhãn</strong> — chỉ dùng điểm dự đoán để gợi ý tin nghi sai nhãn cần rà lại.</div>
          </div>
        </div>
      </div>
      {footer_html(12, total)}
    </section>
    """)

    # Slide 13: Summary
    slides.append(f"""
    <section class="slide">
      {header_html("Mục 3.5 · Tổng kết", "5 Thông Điệp Chính Từ Bộ Dữ Liệu", "Nguyễn Lê Anh Tuấn")}
      <div class="content" style="justify-content: space-between; gap: 11px;">
        <div class="finding-row finding-row--hl">
          <div class="finding-num">01</div>
          <div class="finding-text"><strong>Bất ngờ nhất (Q5):</strong> Tương quan âm TTR – số kỹ năng (<code>−0,376</code>) là ảo giác do độ dài (còn <code>−0,011</code> khi kiểm soát).</div>
        </div>
        <div class="finding-row">
          <div class="finding-num">02</div>
          <div class="finding-text"><strong>Kỹ năng mềm (Q1):</strong> Data Analyst (<code>5,07%</code>) &gt; Data Scientist (<code>3,82%</code>) &gt; Data Engineer (<code>1,83%</code>).</div>
        </div>
        <div class="finding-row">
          <div class="finding-num">03</div>
          <div class="finding-text"><strong>Cấp bậc (Q3):</strong> Mid senior chỉ đòi hỏi nhiều kỹ năng hơn rõ rệt ở Data Analyst (<code>+2,52 mục/tin</code>).</div>
        </div>
        <div class="finding-row">
          <div class="finding-num">04</div>
          <div class="finding-text"><strong>Python vs R (Q4):</strong> Python dẫn trước đồng nhất 9/9 vai trò &amp; 12/12 quốc gia (<code>+26,4 đpt</code>).</div>
        </div>
        <div class="finding-row">
          <div class="finding-num">05</div>
          <div class="finding-text"><strong>ML (Q2 vs Q6):</strong> Kỹ năng dự đoán rất tốt <strong>vai trò</strong> (<code>0,859</code>), nhưng yếu khi dự đoán <strong>cấp bậc</strong> (<code>0,533</code>).</div>
        </div>
      </div>
      {footer_html(13, total)}
    </section>
    """)

    # Slide 14: Future Work & Q&A
    slides.append(f"""
    <section class="slide">
      {header_html("Mục 3.5 & 6 · Hướng mở rộng & Kết thúc", "Giới Hạn, Hướng Phát Triển & Cảm Ơn", "Nguyễn Lê Anh Tuấn")}
      <div class="content">
        <div class="cols-3" style="flex: 0.9;">
          <div class="card">
            <div class="card-title">1. Kiểm toán nhãn</div>
            <div style="font-size:18px; line-height:1.35;">Đối chiếu tiêu đề–mô tả cho các tin nhầm DA–DS (Q2) và Associate sai ngưỡng (Q6).</div>
          </div>
          <div class="card">
            <div class="card-title">2. Dữ liệu đa thời điểm</div>
            <div style="font-size:18px; line-height:1.35;">Thu thập thêm đợt mới (ngoài snapshot 01/2024, 84% Mỹ) để kiểm định theo thời gian.</div>
          </div>
          <div class="card">
            <div class="card-title">3. Đo TTR tinh hơn</div>
            <div style="font-size:18px; line-height:1.35;">Lấy mẫu nhiều cửa sổ 100 token dọc theo mô tả để kiểm tra ổn định nội dung.</div>
          </div>
        </div>

        <div class="card card--navy" style="flex: 1.1; align-items: center; text-align: center;">
          <div style="font-size: 36px; font-weight: 800; color: #ffffff;">Cảm ơn thầy/cô đã lắng nghe!</div>
          <div style="font-size: 20px; color: #5eead4; margin-top: 6px;">Nhóm sẵn sàng bước vào phần Hỏi &amp; Đáp (10 phút)</div>
          <div style="font-size: 16px; color: #cbd5e1; margin-top: 10px;">
            Phúc (24120123) · Tân (24120135) · Tuấn (24120153) · Minh bạch AI tại <code>LLM_USAGE.md</code>
          </div>
        </div>
      </div>
      {footer_html(14, total)}
    </section>
    """)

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
    parser = argparse.ArgumentParser(description="Generate slides HTML and PDF from notebooks.")
    parser.add_argument(
        "--html-only",
        action="store_true",
        help="Only extract figures and write HTML without exporting slides.pdf.",
    )
    args = parser.parse_args()

    extracted = extract_notebook_figures(NOTEBOOKS_DIR, FIGURES_DIR)
    print(f"Extracted {len(extracted)} figures to {FIGURES_DIR}")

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
