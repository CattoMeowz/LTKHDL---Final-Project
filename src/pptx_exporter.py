"""
Export the 14-slide CSC17104 presentation to an editable PowerPoint (.pptx) file
matching the Cartoon Blue Minitheme documented in ``DESIGN.md``.

Requires ``python-pptx`` and ``Pillow`` (installed in ``min_ds-env``).
"""

from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

# Palette from DESIGN.md
INK = RGBColor(0x19, 0x19, 0x19)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
BLUE = RGBColor(0x7F, 0xAD, 0xF7)
SLATE = RGBColor(0xCE, 0xD9, 0xE2)
MUTED = RGBColor(0x47, 0x55, 0x69)
FOOTER_GRAY = RGBColor(0x64, 0x74, 0x8B)
SOFT_BLUE_BG = RGBColor(0xF3, 0xF7, 0xFE)

FONT_NAME = "Nunito"
SLIDE_W = Inches(13.333)
SLIDE_H = Inches(7.5)

SPEAKER_NOTES: dict[int, str] = {
    1: (
        "Võ Hoàng Phúc (0:00-0:25): Chào thầy/cô và các bạn. Nhóm gồm Phúc, Tân và Tuấn "
        "trình bày khảo sát từ 12.217 tin tuyển dụng ngành Dữ liệu trên LinkedIn (2024), "
        "tập trung vào kiểm chứng thống kê theo cụm công ty và mô hình ML chống rò rỉ."
    ),
    2: (
        "Võ Hoàng Phúc (0:25-1:20): Dữ liệu Kaggle (asaniczka, ODC-By 1.0) thu thập 12-17/01/2024, "
        "3 bảng khớp 1-1 qua job_link. Lệch mạnh: 84,24% Mỹ, 99,76% Onsite, 89,38% Mid senior, "
        "3.947 công ty (tối đa 732 tin/đơn vị) -> dùng Bootstrap theo cụm công ty và GroupSplit."
    ),
    3: (
        "Nguyễn Đức Duy Tân (1:20-2:25): Kiểm toán dữ liệu phát hiện 3 điểm: "
        "(1) search_position và job_title bất đồng 43,84% -> chuẩn hóa vai trò từ job_title; "
        "(2) 27,57% trùng cặp tiêu đề-công ty; (3) xóa Show more/less ở 12.206 mô tả, khử kỹ năng lặp."
    ),
    4: (
        "Nguyễn Đức Duy Tân (2:25-3:00): Tổng quan 6 câu hỏi nghiên cứu chia đều 3 thành viên "
        "(Phúc Q1-Q2, Tân Q3-Q4, Tuấn Q5-Q6), kết hợp 4 câu Non-ML (D1, D3-D6) và 2 câu ML."
    ),
    5: (
        "Võ Hoàng Phúc (3:00-4:30): Q1 trên 4.821 tin (1.924 công ty): Data Analyst 5,07% > "
        "Data Scientist 3,82% > Data Engineer 1,83% (p_Holm = 0,0015). Giữ vững thứ hạng ở Mỹ, Anh, "
        "Canada, cả 2 cấp bậc và qua 3 kiểm tra độ bền (đảo nhẹ ở Úc với n=121)."
    ),
    6: (
        "Võ Hoàng Phúc (4:30-5:35): Q2 ML chỉ dùng job_skills, khử 10 bộ trùng -> 4.811 tin, "
        "chia 385 công ty mới làm test (796 tin). Linear SVM đạt Macro-F1 0,859 (baseline 0,223). "
        "DA & DE ~0,89 F1, DS 0,79; nhầm nhiều nhất cặp DA <-> DS (48 lỗi, 8,6%)."
    ),
    7: (
        "Võ Hoàng Phúc (5:35-6:40): Diễn giải hệ số Linear SVM: DA gắn với data analysis/tableau/excel; "
        "DE với data pipelines/etl/snowflake; DS với machine learning/nlp/r. Lỗi chủ yếu ở vị trí lai "
        "hoặc quản lý -> gợi ý gắn thẻ tự động, gắn cờ vùng biên DA-DS rà soát."
    ),
    8: (
        "Nguyễn Đức Duy Tân (6:40-8:10): Q3 trên 12.212 tin: toàn mẫu Mid > Associate +1,27 mục "
        "nhưng CI [-0,22; +2,93] chứa 0 (d=0,101). Chỉ Data Analyst chênh có ý nghĩa +2,52 mục/tin "
        "(CI [+1,16; +4,09], d=0,235). DS & DE đòi ~27 mục ngay từ bậc Associate."
    ),
    9: (
        "Nguyễn Đức Duy Tân (8:10-9:45): Q4 trên 12.212 tin: Python 38,9% > R 12,5% (+26,4 đpt, OR=4,46). "
        "Python thắng R ở cả 9/9 ô vai trò x quy mô và 12/12 ô quốc gia x quy mô. Khi bỏ công ty >100 tin, "
        "mức chênh nhóm Large giảm từ 42,4 xuống 22,4 đpt."
    ),
    10: (
        "Nguyễn Lê Anh Tuấn (9:45-11:35): Q5 (n=12.211) - Phát hiện bất ngờ nhất: mô tả dài có nhiều kỹ năng "
        "(+0,447), tương quan thô TTR-kỹ năng là -0,376 nhưng thực chất TTR tụt theo độ dài (-0,829). "
        "Xét độ dài (Partial Spearman) về -0,011 (CI chứa 0); cửa sổ 100 token đầu về +0,003."
    ),
    11: (
        "Nguyễn Lê Anh Tuấn (11:35-12:45): Q6 ML (12.207 tin): Associate chỉ chiếm 9,51% tập test "
        "(269/2.829 tin, 790 công ty mới). Random Forest đạt Macro-F1 0,533 (baseline 0,475), "
        "Recall 43,5% nhưng Precision chỉ 15,8% (báo nhầm 622 ca Mid senior)."
    ),
    12: (
        "Nguyễn Lê Anh Tuấn (12:45-13:45): Q6 Permutation Importance: danh sách kỹ năng đóng vai trò chính "
        "(-0,0424), nổi bật data entry & attention to detail nên hay báo nhầm Senior Data Entry. "
        "Không tự động gắn nhãn, chỉ dùng gợi ý rà soát tin nghi lệch nhãn."
    ),
    13: (
        "Nguyễn Lê Anh Tuấn (13:45-14:25): Tổng kết 5 thông điệp chính từ Q1-Q6: ảo giác độ dài ở Q5, "
        "kỹ năng mềm DA cao nhất (Q1), chênh cấp bậc chỉ rõ ở DA (Q3), Python áp đảo R (Q4), "
        "kỹ năng đoán tốt vai trò nhưng yếu ở cấp bậc (Q2 vs Q6)."
    ),
    14: (
        "Nguyễn Lê Anh Tuấn (14:25-15:00): Giới hạn (snapshot 6 ngày 01/2024, 84% Mỹ, phụ thuộc NER) "
        "& 3 hướng mở rộng (kiểm toán nhãn, đa thời điểm, cửa sổ TTR cố định). Cảm ơn & Q&A 10 phút."
    ),
}


def generate_doodle_background_png(out_path: Path) -> Path:
    """Create a 16:9 white background image tiled with subtle Cartoon Blue doodles."""
    w, h = 1600, 900
    tile = 160
    pastel_blue = (218, 232, 253)  # ~30% opacity #7fadf7 over white
    img = Image.new("RGB", (w, h), (255, 255, 255))
    draw = ImageDraw.Draw(img)

    for ox in range(0, w, tile):
        for oy in range(0, h, tile):
            draw.ellipse([ox + 17, oy + 17, ox + 31, oy + 31], outline=pastel_blue, width=3)
            draw.polygon([(ox + 74, oy + 16), (ox + 86, oy + 32), (ox + 66, oy + 34)], outline=pastel_blue, width=3)
            draw.line([(ox + 18, oy + 72), (ox + 26, oy + 64), (ox + 34, oy + 72), (ox + 42, oy + 64)], fill=pastel_blue, width=3)
            draw.ellipse([ox + 73, oy + 73, ox + 83, oy + 83], outline=pastel_blue, width=3)
            draw.polygon([(ox + 34, oy + 120), (ox + 46, oy + 138), (ox + 22, oy + 136)], outline=pastel_blue, width=3)
            draw.ellipse([ox + 128, oy + 118, ox + 144, oy + 134], outline=pastel_blue, width=3)
            for dx, dy in [(52, 48), (104, 54), (54, 102), (144, 92), (14, 146)]:
                draw.ellipse([ox + dx - 3, oy + dy - 3, ox + dx + 3, oy + dy + 3], fill=pastel_blue)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    img.save(out_path, format="PNG")
    return out_path


def _add_rect(slide, left, top, width, height, fill_rgb=None, line_rgb=None, line_pt=0, rounded=False, rotation=0.0):
    shape_type = MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE
    shp = slide.shapes.add_shape(shape_type, left, top, width, height)
    if rounded:
        shp.adjustments[0] = 0.10
    if fill_rgb is not None:
        shp.fill.solid()
        shp.fill.fore_color.rgb = fill_rgb
    else:
        shp.fill.background()
    if line_rgb is not None and line_pt > 0:
        shp.line.color.rgb = line_rgb
        shp.line.width = Pt(line_pt)
    else:
        shp.line.fill.background()
    if rotation:
        shp.rotation = rotation
    return shp


def _add_oval(slide, left, top, width, height, fill_rgb, line_rgb=None, line_pt=0):
    shp = slide.shapes.add_shape(MSO_SHAPE.OVAL, left, top, width, height)
    shp.fill.solid()
    shp.fill.fore_color.rgb = fill_rgb
    if line_rgb is not None and line_pt > 0:
        shp.line.color.rgb = line_rgb
        shp.line.width = Pt(line_pt)
    else:
        shp.line.fill.background()
    return shp


def _add_textbox(slide, left, top, width, height, text="", size=18, bold=False, color=INK, align=PP_ALIGN.LEFT):
    tb = slide.shapes.add_textbox(left, top, width, height)
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = Pt(4)
    tf.margin_right = Pt(4)
    tf.margin_top = Pt(2)
    tf.margin_bottom = Pt(2)
    p = tf.paragraphs[0]
    p.alignment = align
    if text:
        run = p.add_run()
        run.text = text
        run.font.name = FONT_NAME
        run.font.size = Pt(size)
        run.font.bold = bold
        run.font.color.rgb = color
    return tb


def _add_rich_runs(paragraph, parts: list[tuple[str, bool, RGBColor]], size: int):
    for text, is_bold, color in parts:
        run = paragraph.add_run()
        run.text = text
        run.font.name = FONT_NAME
        run.font.size = Pt(size)
        run.font.bold = is_bold
        run.font.color.rgb = color


def add_slide_chrome(slide, bg_png: Path, slide_no: int, total: int, variant: int, show_footer: bool = True):
    """Apply the doodle pattern, corner organic shapes, and tilted white frame."""
    slide.shapes.add_picture(str(bg_png), Inches(0), Inches(0), width=SLIDE_W, height=SLIDE_H)

    rot = -0.55 if variant % 2 == 0 else 0.55
    _add_rect(
        slide,
        Inches(0.56), Inches(0.40), Inches(12.21), Inches(6.68),
        fill_rgb=WHITE, line_rgb=INK, line_pt=3.25, rounded=False, rotation=rot,
    )

    # Corner decorative ovals matching the 4-color palette
    combos = [
        (BLUE, INK, SLATE, BLUE),
        (SLATE, BLUE, INK, SLATE),
        (INK, SLATE, BLUE, INK),
    ]
    tl, tr, bl, br = combos[variant % 3]
    _add_oval(slide, Inches(-0.35), Inches(-0.35), Inches(1.15), Inches(0.95), tl)
    _add_oval(slide, Inches(12.35), Inches(-0.35), Inches(1.30), Inches(1.05), tr)
    _add_oval(slide, Inches(-0.35), Inches(6.75), Inches(1.15), Inches(1.00), bl)
    _add_oval(slide, Inches(12.35), Inches(6.70), Inches(1.30), Inches(1.05), br)

    if show_footer:
        _add_textbox(
            slide, Inches(1.45), Inches(6.72), Inches(8.0), Inches(0.32),
            "CSC17104 · LinkedIn Data Science Job Postings (2024)",
            size=11, bold=True, color=FOOTER_GRAY,
        )
        _add_textbox(
            slide, Inches(10.5), Inches(6.72), Inches(1.35), Inches(0.32),
            f"{slide_no} / {total}",
            size=11, bold=True, color=FOOTER_GRAY, align=PP_ALIGN.RIGHT,
        )

    note = SPEAKER_NOTES.get(slide_no)
    if note:
        slide.notes_slide.notes_text_frame.text = note


def add_header(slide, kicker: str, title_parts: list[tuple[str, RGBColor]], speaker: str, center: bool = False):
    align = PP_ALIGN.CENTER if center else PP_ALIGN.LEFT
    k_left = Inches(4.5) if center else Inches(0.96)
    k_w = Inches(4.3) if center else Inches(3.2)
    kpill = _add_rect(slide, k_left, Inches(0.68), k_w, Inches(0.32), fill_rgb=SLATE, rounded=True)
    kpill.adjustments[0] = 0.45
    kpill.text_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
    kp = kpill.text_frame.paragraphs[0]
    kp.alignment = PP_ALIGN.CENTER
    _add_rich_runs(kp, [(kicker, True, INK)], size=11)

    t_left = Inches(1.2) if center else Inches(0.96)
    t_w = Inches(10.9) if center else Inches(8.8)
    tb = _add_textbox(slide, t_left, Inches(1.04), t_w, Inches(0.62), align=align)
    _add_rich_runs(tb.text_frame.paragraphs[0], [(t, True, c) for t, c in title_parts], size=27)

    if not center:
        spill = _add_rect(slide, Inches(10.0), Inches(0.76), Inches(2.38), Inches(0.42), fill_rgb=INK, rounded=True)
        spill.adjustments[0] = 0.45
        spill.text_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
        sp = spill.text_frame.paragraphs[0]
        sp.alignment = PP_ALIGN.CENTER
        _add_rich_runs(sp, [(speaker, True, WHITE)], size=12.5)


def add_picture_fit(slide, img_path: Path, left, top, max_w, max_h, border: bool = True):
    """Add an image inside a clean frame preserving its exact aspect ratio."""
    if border:
        _add_rect(slide, left, top, max_w, max_h, fill_rgb=WHITE, line_rgb=INK, line_pt=2.0, rounded=True)
    pad = Inches(0.10)
    avail_w = max_w - 2 * pad
    avail_h = max_h - 2 * pad

    with Image.open(img_path) as im:
        iw, ih = im.size
    ratio = iw / ih
    box_ratio = avail_w / avail_h

    if ratio >= box_ratio:
        pic_w = avail_w
        pic_h = int(avail_w / ratio)
    else:
        pic_h = avail_h
        pic_w = int(avail_h * ratio)

    pic_left = left + (max_w - pic_w) // 2
    pic_top = top + (max_h - pic_h) // 2
    slide.shapes.add_picture(str(img_path), pic_left, pic_top, width=pic_w, height=pic_h)


def add_stage_card(slide, left, top, width, height, pill_text: str, val_text: str, sub_text: str, blue_bg: bool = False):
    bg = SOFT_BLUE_BG if blue_bg else WHITE
    border = BLUE if blue_bg else INK
    _add_rect(slide, left, top, width, height, fill_rgb=bg, line_rgb=border, line_pt=2.0, rounded=True)

    pill = _add_rect(slide, left + Inches(0.18), top + Inches(0.16), width - Inches(0.36), Inches(0.32), fill_rgb=INK, rounded=True)
    pill.adjustments[0] = 0.45
    pill.text_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
    pp = pill.text_frame.paragraphs[0]
    pp.alignment = PP_ALIGN.CENTER
    _add_rich_runs(pp, [(pill_text, True, WHITE)], size=11.5)

    _add_textbox(
        slide, left + Inches(0.12), top + Inches(0.56), width - Inches(0.24), Inches(0.54),
        val_text, size=24, bold=True, color=INK, align=PP_ALIGN.CENTER,
    )
    _add_textbox(
        slide, left + Inches(0.12), top + Inches(1.10), width - Inches(0.24), height - Inches(1.18),
        sub_text, size=13, bold=True, color=MUTED, align=PP_ALIGN.CENTER,
    )


def add_bullets(slide, left, top, width, height, items: list[list[tuple[str, bool, RGBColor]]], size: int = 16.5):
    tb = _add_textbox(slide, left, top, width, height)
    tf = tb.text_frame
    for idx, parts in enumerate(items):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.space_after = Pt(10)
        _add_rich_runs(p, [("•  ", True, BLUE)] + parts, size=size)


def export_pptx(figures_dir: Path, out_pptx: Path, bg_png: Path) -> Path:
    """Build the editable 14-slide PowerPoint presentation at ``out_pptx``."""
    generate_doodle_background_png(bg_png)
    prs = Presentation()
    prs.slide_width = SLIDE_W
    prs.slide_height = SLIDE_H
    blank = prs.slide_layouts[6]
    total = 14

    def fig(name: str) -> Path:
        return figures_dir / name

    # Slide 1: Cover
    s1 = prs.slides.add_slide(blank)
    add_slide_chrome(s1, bg_png, 1, total, 0, show_footer=False)
    kp = _add_rect(s1, Inches(1.0), Inches(1.05), Inches(3.2), Inches(0.38), fill_rgb=SLATE, rounded=True)
    kp.adjustments[0] = 0.45
    kp.text_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
    kp.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
    _add_rich_runs(kp.text_frame.paragraphs[0], [("CSC17104 · ĐỒ ÁN CUỐI KỲ", True, INK)], size=12)

    tb1 = _add_textbox(s1, Inches(1.0), Inches(1.60), Inches(8.6), Inches(2.6))
    tf1 = tb1.text_frame
    _add_rich_runs(tf1.paragraphs[0], [("Khảo Sát ", True, INK), ("Kỹ Năng", True, BLUE)], size=42)
    p2 = tf1.add_paragraph()
    _add_rich_runs(p2, [("& Cơ Hội Việc Làm", True, INK)], size=42)
    p3 = tf1.add_paragraph()
    _add_rich_runs(p3, [("Ngành ", True, INK), ("Dữ Liệu", True, BLUE)], size=42)

    dp = _add_rect(s1, Inches(1.0), Inches(4.35), Inches(6.6), Inches(0.50), fill_rgb=INK, rounded=True)
    dp.adjustments[0] = 0.40
    dp.text_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
    dp.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
    _add_rich_runs(dp.text_frame.paragraphs[0], [("12.217 tin tuyển dụng LinkedIn (2024) · 15 phút trình bày", True, WHITE)], size=14.5)

    for idx, (name, sid) in enumerate([("Phúc", "24120123"), ("Tân", "24120135"), ("Tuấn", "24120153")]):
        chip = _add_rect(s1, Inches(1.0 + idx * 2.45), Inches(5.15), Inches(2.28), Inches(0.52), fill_rgb=WHITE, line_rgb=INK, line_pt=2.0, rounded=True)
        chip.text_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
        chip.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
        _add_rich_runs(chip.text_frame.paragraphs[0], [(f"{name} · ", True, INK), (sid, True, BLUE)], size=15)

    # Mascot badge on right
    cat_card = _add_rect(s1, Inches(9.4), Inches(1.70), Inches(2.85), Inches(3.85), fill_rgb=SOFT_BLUE_BG, line_rgb=INK, line_pt=2.5, rounded=True)
    cat_circle = _add_oval(s1, Inches(9.88), Inches(2.35), Inches(1.90), Inches(1.90), BLUE, INK, 3.0)
    cat_circle.text_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
    cat_circle.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
    _add_rich_runs(cat_circle.text_frame.paragraphs[0], [("DATA!", True, INK)], size=28)
    _add_textbox(s1, Inches(9.55), Inches(4.45), Inches(2.55), Inches(0.8), "Nhóm 3 thành viên\nPhân tích & Machine Learning", size=13.5, bold=True, color=INK, align=PP_ALIGN.CENTER)

    # Slide 2: 3.1 Big Number Spotlight
    s2 = prs.slides.add_slide(blank)
    add_slide_chrome(s2, bg_png, 2, total, 1)
    add_header(s2, "Mục 3.1 · Thu thập dữ liệu", [("Bối Cảnh & ", INK), ("Thiên Lệch", BLUE), (" Nguồn Dữ Liệu", INK)], "Võ Hoàng Phúc")
    bn = _add_textbox(s2, Inches(2.0), Inches(1.80), Inches(9.3), Inches(1.25), align=PP_ALIGN.CENTER)
    _add_rich_runs(bn.text_frame.paragraphs[0], [("12", True, INK), (".", True, BLUE), ("217", True, INK)], size=72)
    dp2 = _add_rect(s2, Inches(2.55), Inches(3.15), Inches(8.23), Inches(0.52), fill_rgb=INK, rounded=True)
    dp2.adjustments[0] = 0.45
    dp2.text_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
    dp2.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
    _add_rich_runs(dp2.text_frame.paragraphs[0], [("Tin tuyển dụng khớp 1–1 trên 3 bảng · Kaggle ODC-By 1.0 (12–17/01/2024)", True, WHITE)], size=14)

    for idx, (val, lbl, sub, bg_c, val_c) in enumerate([
        ("84,24%", "Truy vấn tại Mỹ", "99,76% gắn nhãn Onsite", BLUE, BLUE),
        ("89,38%", "Cấp bậc Mid senior", "Associate chỉ có 10,62%", INK, INK),
        ("3.947", "Công ty phân biệt", "Kiểm chứng theo cụm công ty", SLATE, MUTED),
    ]):
        cx = Inches(1.55 + idx * 3.50)
        _add_oval(s2, cx, Inches(3.98), Inches(3.15), Inches(2.35), WHITE, bg_c, 6.5)
        _add_textbox(s2, cx + Inches(0.15), Inches(4.32), Inches(2.85), Inches(0.70), val, size=34, bold=True, color=val_c, align=PP_ALIGN.CENTER)
        _add_textbox(s2, cx + Inches(0.15), Inches(5.05), Inches(2.85), Inches(0.40), lbl, size=15, bold=True, color=INK, align=PP_ALIGN.CENTER)
        _add_textbox(s2, cx + Inches(0.15), Inches(5.45), Inches(2.85), Inches(0.45), sub, size=12.5, bold=True, color=MUTED, align=PP_ALIGN.CENTER)

    # Slide 3: 3.2 Split List + Visual
    s3 = prs.slides.add_slide(blank)
    add_slide_chrome(s3, bg_png, 3, total, 2)
    add_header(s3, "Mục 3.2 · Khám phá & làm sạch", [("3 Phát Hiện Khi ", INK), ("Kiểm Toán", BLUE), (" Dữ Liệu", INK)], "Nguyễn Đức Duy Tân")
    add_bullets(s3, Inches(0.98), Inches(2.15), Inches(4.35), Inches(4.1), [
        [("Bất đồng nhãn 43,84%: ", True, INK), ("Bỏ search_position nhiễu, chuẩn hóa vai trò từ job_title.", False, INK)],
        [("Trùng lặp 27,57%: ", True, INK), ("Nhiều tin trùng tiêu đề–công ty; top tài khoản đăng 732 tin.", False, INK)],
        [("Nhiễu scrape: ", True, INK), ("Xóa Show more/less ở 12.206 mô tả & khử kỹ năng lặp.", False, INK)],
    ], size=17.5)
    add_picture_fit(s3, fig("01_collection_exploration__fig2.png"), Inches(5.45), Inches(1.75), Inches(6.92), Inches(4.78))

    # Slide 4: 3.3 TOC Circle-Badge Grid
    s4 = prs.slides.add_slide(blank)
    add_slide_chrome(s4, bg_png, 4, total, 3)
    add_header(s4, "Mục 3.3 · Phân công nhóm", [("6 Câu Hỏi", BLUE), (" Nghiên Cứu", INK)], "Nguyễn Đức Duy Tân", center=True)
    toc_items = [
        ("01", "Kỹ năng mềm theo vai trò", "Phúc · Non-ML (D1, D3–D6)"),
        ("04", "5 công nghệ & Python vs R", "Tân · Non-ML (D1, D3–D6)"),
        ("02", "Dự đoán vai trò từ kỹ năng", "Phúc · ML Multiclass (SVM)"),
        ("05", "Độ dài, TTR & số kỹ năng", "Tuấn · Non-ML (D1, D3–D6)"),
        ("03", "Số kỹ năng theo cấp bậc", "Tân · Non-ML (D1, D3–D5)"),
        ("06", "Dự đoán cấp bậc công việc", "Tuấn · ML Binary (Random Forest)"),
    ]
    for idx, (num, title, sub) in enumerate(toc_items):
        col, row = idx % 2, idx // 2
        x = Inches(1.25 + col * 5.65)
        y = Inches(2.10 + row * 1.48)
        circ = _add_oval(s4, x, y, Inches(0.88), Inches(0.88), INK)
        circ.text_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
        circ.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
        _add_rich_runs(circ.text_frame.paragraphs[0], [(num, True, WHITE)], size=22)
        _add_textbox(s4, x + Inches(1.05), y + Inches(0.06), Inches(4.25), Inches(0.42), title, size=18.5, bold=True, color=INK)
        _add_textbox(s4, x + Inches(1.05), y + Inches(0.48), Inches(4.25), Inches(0.35), sub, size=14, bold=True, color=MUTED)

    # Slide 5: Q1
    s5 = prs.slides.add_slide(blank)
    add_slide_chrome(s5, bg_png, 5, total, 4)
    add_header(s5, "Q1 · Non-ML", [("Kỹ Năng Mềm: ", INK), ("Analyst", BLUE), (" Cao Nhất", INK)], "Võ Hoàng Phúc")
    for idx, (lbl, val, hl) in enumerate([
        ("Data Analyst", "5,07%", True),
        ("Data Scientist", "3,82%", False),
        ("Data Engineer", "1,83%", False),
    ]):
        y = Inches(1.90 + idx * 0.86)
        _add_rect(s5, Inches(0.98), y, Inches(4.25), Inches(0.72), fill_rgb=(SOFT_BLUE_BG if hl else WHITE), line_rgb=(BLUE if hl else INK), line_pt=2.0, rounded=True)
        _add_textbox(s5, Inches(1.16), y + Inches(0.16), Inches(2.5), Inches(0.42), lbl, size=17.5, bold=True, color=INK)
        _add_textbox(s5, Inches(3.55), y + Inches(0.11), Inches(1.5), Inches(0.50), val, size=24, bold=True, color=(BLUE if hl else INK), align=PP_ALIGN.RIGHT)
    add_bullets(s5, Inches(0.98), Inches(4.65), Inches(4.25), Inches(1.8), [
        [("Khác biệt có ý nghĩa (", False, INK), ("p_Holm = 0,0015", True, INK), (").", False, INK)],
        [("Giữ vững qua 3 kiểm tra độ bền (đảo ở Úc, n=121).", False, INK)],
    ], size=16)
    add_picture_fit(s5, fig("02_analysis_q1_soft_skills_by_role__fig1.png"), Inches(5.45), Inches(1.78), Inches(6.92), Inches(4.72))

    # Slide 6: Q2 ML
    s6 = prs.slides.add_slide(blank)
    add_slide_chrome(s6, bg_png, 6, total, 5)
    add_header(s6, "Q2 · Machine Learning", [("Dự Đoán Vai Trò Đạt ", INK), ("Macro-F1 = 0,859", BLUE)], "Võ Hoàng Phúc")
    add_stage_card(s6, Inches(0.98), Inches(1.88), Inches(4.25), Inches(1.65), "Linear SVM · 385 công ty test", "0,859 Macro-F1", "Baseline đa số: 0,223 · Accuracy: 87,4%", blue_bg=True)
    add_bullets(s6, Inches(0.98), Inches(3.75), Inches(4.25), Inches(2.55), [
        [("Chỉ dùng job_skills, khử 10 bộ trùng, chia theo công ty.", False, INK)],
        [("DA & DE đạt F1 ~0,89; DS đạt 0,79.", False, INK)],
        [("Nhầm nhiều nhất: ", False, INK), ("DA <-> DS", True, INK), (" (48 lỗi, 8,6%).", False, INK)],
    ], size=16.5)
    add_picture_fit(s6, fig("03_ml_q2_predict_job_role__fig2.png"), Inches(5.45), Inches(1.78), Inches(6.92), Inches(4.72))

    # Slide 7: Q2 Interpretation
    s7 = prs.slides.add_slide(blank)
    add_slide_chrome(s7, bg_png, 7, total, 0)
    add_header(s7, "Q2 · Diễn giải mô hình", [("Kỹ Năng Phân Biệt Từng ", INK), ("Vai Trò", BLUE)], "Võ Hoàng Phúc")
    add_picture_fit(s7, fig("03_ml_q2_predict_job_role__fig3.png"), Inches(0.98), Inches(1.75), Inches(11.37), Inches(3.38))
    for idx, (role, kw, hl) in enumerate([
        ("Data Analyst", "data analysis · tableau · excel", False),
        ("Data Engineer", "data pipelines · etl · snowflake", False),
        ("Data Scientist", "machine learning · nlp · r", True),
    ]):
        x = Inches(0.98 + idx * 3.87)
        _add_rect(s7, x, Inches(5.28), Inches(3.63), Inches(1.22), fill_rgb=(SOFT_BLUE_BG if hl else WHITE), line_rgb=(BLUE if hl else INK), line_pt=2.0, rounded=True)
        pill = _add_rect(s7, x + Inches(0.18), Inches(5.42), Inches(3.27), Inches(0.32), fill_rgb=INK, rounded=True)
        pill.adjustments[0] = 0.45
        pill.text_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
        pill.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
        _add_rich_runs(pill.text_frame.paragraphs[0], [(role, True, WHITE)], size=12)
        _add_textbox(s7, x + Inches(0.14), Inches(5.84), Inches(3.35), Inches(0.55), kw, size=14.5, bold=True, color=INK, align=PP_ALIGN.CENTER)

    # Slide 8: Q3
    s8 = prs.slides.add_slide(blank)
    add_slide_chrome(s8, bg_png, 8, total, 1)
    add_header(s8, "Q3 · Non-ML", [("Chênh Lệch Cấp Bậc Chỉ Rõ Ở ", INK), ("Data Analyst", BLUE)], "Nguyễn Đức Duy Tân")
    add_stage_card(s8, Inches(0.98), Inches(1.92), Inches(4.25), Inches(1.65), "Data Analyst (Mid - Associate)", "+2,52 mục/tin", "CI [+1,16; +4,09] · Cohen's d = 0,235", blue_bg=True)
    add_bullets(s8, Inches(0.98), Inches(3.85), Inches(4.25), Inches(2.2), [
        [("Toàn mẫu (12.212 tin): ", True, INK), ("+1,27 mục nhưng CI chứa 0.", False, INK)],
        [("DS & DE: ", True, INK), ("Yêu cầu ~27 mục ngay từ bậc Associate.", False, INK)],
    ], size=17)
    add_picture_fit(s8, fig("02_analysis_q3_skill_count_by_seniority__fig2.png"), Inches(5.45), Inches(1.78), Inches(6.92), Inches(4.72))

    # Slide 9: Q4
    s9 = prs.slides.add_slide(blank)
    add_slide_chrome(s9, bg_png, 9, total, 2)
    add_header(s9, "Q4 · Non-ML", [("Ưu Thế Đồng Nhất Của ", INK), ("Python", BLUE), (" So Với R", INK)], "Nguyễn Đức Duy Tân")
    for idx, (p_t, v_t, s_t, hl) in enumerate([
        ("Toàn mẫu (n = 12.212)", "38,9% vs 12,5%", "Python - R = +26,4 đpt (OR = 4,46)", True),
        ("Kiểm soát tầng", "9/9 & 12/12 ô", "Python thắng ở mọi vai trò & quốc gia", False),
        ("Bỏ công ty >100 tin", "42,4 -> 22,4 đpt", "Độ nhạy nhóm Large (>=50 tin)", False),
    ]):
        add_stage_card(s9, Inches(0.98 + idx * 3.87), Inches(1.76), Inches(3.63), Inches(1.58), p_t, v_t, s_t, blue_bg=hl)
    add_picture_fit(s9, fig("02_analysis_q4_technology_demand_by_posting_volume__fig1.png"), Inches(0.98), Inches(3.50), Inches(5.58), Inches(3.04))
    add_picture_fit(s9, fig("02_analysis_q4_technology_demand_by_posting_volume__fig2.png"), Inches(6.77), Inches(3.50), Inches(5.58), Inches(3.04))

    # Slide 10: Q5
    s10 = prs.slides.add_slide(blank)
    add_slide_chrome(s10, bg_png, 10, total, 3)
    add_header(s10, "Q5 · Phát hiện bất ngờ nhất", [("Ảo Giác ", INK), ("TTR", BLUE), (" Biến Mất Khi Xét Độ Dài", INK)], "Nguyễn Lê Anh Tuấn")
    add_picture_fit(s10, fig("02_analysis_q5_description_length_vocabulary_and_skill_count__fig1.png"), Inches(0.98), Inches(1.74), Inches(11.37), Inches(3.06))
    for idx, (p_t, v_t, s_t, hl) in enumerate([
        ("1. Tương quan thô", "-0,376", "Nhiễu do độ dài (r_s = -0,829)", False),
        ("2. Xét độ dài (Partial)", "-0,011", "CI [-0,047; +0,024] (chứa 0)", True),
        ("3. Cửa sổ 100 token đầu", "+0,003", "Cùng 11.940 tin (toàn văn -0,340)", False),
    ]):
        add_stage_card(s10, Inches(0.98 + idx * 3.87), Inches(4.94), Inches(3.63), Inches(1.58), p_t, v_t, s_t, blue_bg=hl)

    # Slide 11: Q6 ML
    s11 = prs.slides.add_slide(blank)
    add_slide_chrome(s11, bg_png, 11, total, 4)
    add_header(s11, "Q6 · Machine Learning", [("Dự Đoán Cấp Bậc: ", INK), ("Rủi Ro", BLUE), (" Báo Nhầm Cao", INK)], "Nguyễn Lê Anh Tuấn")
    for idx, (p_t, v_t, s_t, hl) in enumerate([
        ("Lớp Associate (Test)", "9,51%", "269 / 2.829 tin (790 công ty mới)", False),
        ("Random Forest", "0,533 Macro-F1", "Baseline: 0,475 · LogReg: 0,503", True),
        ("Precision / Recall", "15,8% / 43,5%", "AP = 0,162 (Baseline 0,095)", False),
    ]):
        add_stage_card(s11, Inches(0.98 + idx * 3.87), Inches(1.76), Inches(3.63), Inches(1.58), p_t, v_t, s_t, blue_bg=hl)
    add_picture_fit(s11, fig("03_ml_q6_predict_job_seniority__fig1.png"), Inches(0.98), Inches(3.50), Inches(11.37), Inches(3.04))

    # Slide 12: Q6 Interpretation
    s12 = prs.slides.add_slide(blank)
    add_slide_chrome(s12, bg_png, 12, total, 5)
    add_header(s12, "Q6 · Diễn giải & Lỗi", [("Tín Hiệu Kỹ Năng & ", INK), ("Khuyến Nghị", BLUE), (" Thực Tế", INK)], "Nguyễn Lê Anh Tuấn")
    add_picture_fit(s12, fig("03_ml_q6_predict_job_seniority__fig3.png"), Inches(0.98), Inches(1.74), Inches(11.37), Inches(3.02))
    for idx, (badge, title, desc) in enumerate([
        ("!", "Bẫy nhãn kỹ năng", "data entry & attention to detail kéo nhầm tin Senior Data Entry."),
        ("✓", "Không tự động gắn nhãn", "Chỉ dùng điểm số gợi ý tin nghi lệch nhãn cho kiểm duyệt viên."),
    ]):
        cx = Inches(0.98 + idx * 5.80)
        circ = _add_oval(s12, cx + Inches(2.55), Inches(4.86), Inches(0.56), Inches(0.56), INK)
        circ.text_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
        circ.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
        _add_rich_runs(circ.text_frame.paragraphs[0], [(badge, True, WHITE)], size=20)
        _add_textbox(s12, cx, Inches(5.46), Inches(5.55), Inches(0.36), title, size=17, bold=True, color=INK, align=PP_ALIGN.CENTER)
        _add_textbox(s12, cx, Inches(5.82), Inches(5.55), Inches(0.72), desc, size=14, bold=True, color=MUTED, align=PP_ALIGN.CENTER)

    # Slide 13: 3.5 Summary Table
    s13 = prs.slides.add_slide(blank)
    add_slide_chrome(s13, bg_png, 13, total, 0)
    add_header(s13, "Mục 3.5 · Tổng kết", [("5 Thông Điệp", BLUE), (" Cốt Lõi", INK)], "Nguyễn Lê Anh Tuấn", center=True)
    rows_data = [
        ("01", "Q5 · Bất ngờ nhất", "Tương quan âm TTR-kỹ năng (-0,376) chỉ là ảo giác do độ dài (còn -0,011)."),
        ("02", "Q1 · Kỹ năng mềm", "Data Analyst (5,07%) > Data Scientist (3,82%) > Data Engineer (1,83%)."),
        ("03", "Q3 · Cấp bậc", "Mid senior chỉ đòi hỏi nhiều kỹ năng hơn rõ rệt ở Data Analyst (+2,52 mục/tin)."),
        ("04", "Q4 · Python vs R", "Python dẫn trước đồng nhất 9/9 vai trò & 12/12 quốc gia (+26,4 đpt)."),
        ("05", "Q2 vs Q6 · ML", "Bộ kỹ năng dự đoán rất tốt vai trò (0,859) nhưng yếu ở cấp bậc (0,533)."),
    ]
    tbl_shape = s13.shapes.add_table(len(rows_data), 3, Inches(1.05), Inches(1.92), Inches(11.23), Inches(4.45))
    tbl = tbl_shape.table
    tbl.columns[0].width = Inches(0.85)
    tbl.columns[1].width = Inches(2.55)
    tbl.columns[2].width = Inches(7.83)
    for r_idx, (num, tag, desc) in enumerate(rows_data):
        c0, c1, c2 = tbl.cell(r_idx, 0), tbl.cell(r_idx, 1), tbl.cell(r_idx, 2)
        c0.fill.solid()
        c0.fill.fore_color.rgb = INK
        c1.fill.solid()
        c1.fill.fore_color.rgb = SOFT_BLUE_BG
        c2.fill.solid()
        c2.fill.fore_color.rgb = WHITE
        for cell, txt, clr, aln, sz in [
            (c0, num, WHITE, PP_ALIGN.CENTER, 16),
            (c1, tag, INK, PP_ALIGN.LEFT, 15),
            (c2, desc, INK, PP_ALIGN.LEFT, 15.5),
        ]:
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            p = cell.text_frame.paragraphs[0]
            p.alignment = aln
            _add_rich_runs(p, [(txt, True, clr)], size=sz)

    # Slide 14: Future Work + Thanks
    s14 = prs.slides.add_slide(blank)
    add_slide_chrome(s14, bg_png, 14, total, 1, show_footer=False)
    for idx, (title, sub, hl) in enumerate([
        ("Kiểm toán nhãn", "Rà vùng nhầm DA-DS & Associate", False),
        ("Dữ liệu đa thời điểm", "Mở rộng ngoài snapshot 01/2024", True),
        ("Cửa sổ TTR cố định", "Đo nhiều đoạn 100 token dọc mô tả", False),
    ]):
        add_stage_card(s14, Inches(0.98 + idx * 3.87), Inches(0.86), Inches(3.63), Inches(1.62), f"Hướng {idx + 1}", title, sub, blue_bg=hl)

    qa_circle = _add_oval(s14, Inches(1.45), Inches(3.20), Inches(2.40), Inches(2.40), BLUE, INK, 3.5)
    qa_circle.text_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
    qa_circle.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
    _add_rich_runs(qa_circle.text_frame.paragraphs[0], [("Q&A!", True, INK)], size=38)

    ty = _add_textbox(s14, Inches(4.55), Inches(3.15), Inches(7.5), Inches(1.25), align=PP_ALIGN.CENTER)
    _add_rich_runs(ty.text_frame.paragraphs[0], [("Cảm ơn", True, INK), ("!", True, BLUE)], size=64)
    _add_textbox(s14, Inches(4.55), Inches(4.42), Inches(7.5), Inches(0.55), "Nhóm sẵn sàng cho 10 phút Hỏi & Đáp", size=20, bold=True, color=MUTED, align=PP_ALIGN.CENTER)

    dp14 = _add_rect(s14, Inches(4.45), Inches(5.20), Inches(7.70), Inches(0.54), fill_rgb=INK, rounded=True)
    dp14.adjustments[0] = 0.45
    dp14.text_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
    dp14.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
    _add_rich_runs(dp14.text_frame.paragraphs[0], [("Phúc (24120123) · Tân (24120135) · Tuấn (24120153) · LLM_USAGE.md", True, WHITE)], size=13.5)

    out_pptx.parent.mkdir(parents=True, exist_ok=True)
    prs.save(str(out_pptx))
    return out_pptx
