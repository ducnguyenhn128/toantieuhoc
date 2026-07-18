# -*- coding: utf-8 -*-
"""
Tao phieu bai tap 2 PHAN cho hoc sinh tieu hoc:

  PHAN 1 - TRA LOI NGAN:  de ben trai, o trong de dien dap an ben phai.
  PHAN 2 - TRINH BAY BAI: de bai, sau do la LUOI O VUONG (giong vo o li)
           de hoc sinh trinh bay cac buoc lam bai.

Luoi o vuong dung lai dung phong cach cua project (xem gen_phieu_D4_o_vuong.py).

Cach dung nhanh (chay truc tiep se sinh 1 phieu MAU):
    python3 make_phieu_2phan.py

Dung nhu thu vien:
    from make_phieu_2phan import build_phieu_2phan
    build_phieu_2phan(
        title="PHIEU LUYEN TAP",
        instr_p1="Tinh nham roi ghi ket qua:",
        part1=["4 + 8", "15 - 7", ...],          # list chuoi de
        instr_p2="Dat tinh roi tinh:",
        part2=["345 x 6", "1234 : 4", ...],
        out="Phieu_mau.docx",
    )

Co the lay de tu 2_Data/data_bai_tap.json (dung --level de sinh tu du lieu that).
"""
import os
import math
import argparse

from docx import Document
from docx.shared import Pt, Cm, Mm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ROW_HEIGHT_RULE, WD_ALIGN_VERTICAL
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

_HERE = os.path.dirname(os.path.abspath(__file__))
_ROOT = os.path.dirname(_HERE)
_DATA = os.path.join(_ROOT, "2_Data", "data_bai_tap.json")

# A4 do rong vung in (cm) = 21 - le trai - le phai
_MARGIN_CM = 1.6
_USABLE_CM = 21.0 - _MARGIN_CM * 2

# ------------------------------------------------------------------ helpers

def add_run(paragraph, text, size=12, bold=False, font_name="Times New Roman"):
    run = paragraph.add_run(text)
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.name = font_name
    rPr = run._element.get_or_add_rPr()
    rFonts = rPr.find(qn('w:rFonts'))
    if rFonts is None:
        rFonts = OxmlElement('w:rFonts')
        rPr.append(rFonts)
    rFonts.set(qn('w:eastAsia'), font_name)
    return run


def remove_table_borders(table):
    tblPr = table._tbl.tblPr
    borders = OxmlElement('w:tblBorders')
    for tag in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'):
        el = OxmlElement('w:%s' % tag)
        el.set(qn('w:val'), 'none'); el.set(qn('w:sz'), '0'); el.set(qn('w:space'), '0')
        borders.append(el)
    tblPr.append(borders)


def set_table_layout_fixed(table):
    tblPr = table._tbl.tblPr
    layout = OxmlElement('w:tblLayout')
    layout.set(qn('w:type'), 'fixed')
    tblPr.append(layout)


def set_row_min_height(row, height_cm, exact=False):
    row.height = Cm(height_cm)
    row.height_rule = WD_ROW_HEIGHT_RULE.EXACTLY if exact else WD_ROW_HEIGHT_RULE.AT_LEAST


def set_cell_borders(cell, top=False, bottom=False, left=False, right=False, sz=12, color="000000"):
    tcPr = cell._tc.get_or_add_tcPr()
    old = tcPr.find(qn('w:tcBorders'))
    if old is not None:
        tcPr.remove(old)
    borders = OxmlElement('w:tcBorders')
    mapping = {'top': top, 'left': left, 'bottom': bottom, 'right': right}
    for tag, on in mapping.items():
        el = OxmlElement('w:%s' % tag)
        if on:
            el.set(qn('w:val'), 'single'); el.set(qn('w:sz'), str(sz))
            el.set(qn('w:space'), '0'); el.set(qn('w:color'), color)
        else:
            el.set(qn('w:val'), 'nil')
        borders.append(el)
    tcPr.append(borders)


def set_cell_margins(cell, top=None, bottom=None, start=None, end=None):
    tcPr = cell._tc.get_or_add_tcPr()
    mar = OxmlElement('w:tcMar')
    for tag, v in (('top', top), ('start', start), ('bottom', bottom), ('end', end)):
        if v is None:
            continue
        el = OxmlElement('w:%s' % tag)
        el.set(qn('w:w'), str(v)); el.set(qn('w:type'), 'dxa')
        mar.append(el)
    tcPr.append(mar)


# ------------------------------------------------------------------ luoi o vuong

def render_square_grid(cell, width_cm, n_rows=4, sq_cm=0.5, sz=2, color="BFBFBF"):
    """Ve luoi o vuong (giong vo o li) trong `cell`: n_rows dong, rong ~width_cm,
    moi o vuong canh ~sq_cm. Dung phong cach cua project (gen_phieu_D4_o_vuong.py)."""
    n_cols = max(6, round(width_cm / sq_cm))
    edge = width_cm / n_cols
    tbl = cell.add_table(rows=n_rows, cols=n_cols)
    tbl.alignment = WD_TABLE_ALIGNMENT.LEFT
    set_table_layout_fixed(tbl)
    tblPr = tbl._tbl.tblPr
    borders = OxmlElement('w:tblBorders')
    for tag in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'):
        el = OxmlElement('w:%s' % tag)
        el.set(qn('w:val'), 'single'); el.set(qn('w:sz'), str(sz))
        el.set(qn('w:space'), '0'); el.set(qn('w:color'), color)
        borders.append(el)
    tblPr.append(borders)
    for row in tbl.rows:
        set_row_min_height(row, edge, exact=True)
        for c in row.cells:
            c.width = Cm(edge)
            set_cell_margins(c, top=0, bottom=0, start=0, end=0)
    return tbl


# ------------------------------------------------------------------ header

def header_custom(doc, title, ten_truong="Talent Math"):
    p0 = doc.add_paragraph(); p0.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p0.paragraph_format.space_after = Pt(2)
    add_run(p0, ten_truong, size=12, bold=True)

    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(6)
    add_run(p, title, size=16, bold=True)

    p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(2)
    add_run(p, "Họ và tên: ________________________     Lớp: __________", size=12)

    p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(8)
    add_run(p, "Ngày: ____ / ____ / ________     Thời gian: ______ phút     Điểm: __________", size=12)


def section_heading(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(6)
    add_run(p, text, size=13, bold=True)


# ------------------------------------------------------------------ PHAN 1: cau hoi ngan (1 cot)

def build_part1(doc, problems, fsz=13, ans_frac=0.2, row_h=1.4):
    """1 cot cau hoi: de bai (dang cau hoi ngan) ben trai, chua ~ans_frac (mac dinh 1/5)
    chieu ngang ben phai co gach chan de hoc sinh viet dap an."""
    rows = len(problems)
    grid = doc.add_table(rows=rows, cols=2)
    grid.alignment = WD_TABLE_ALIGNMENT.CENTER
    grid.autofit = False
    remove_table_borders(grid)
    set_table_layout_fixed(grid)

    w_ans = _USABLE_CM * ans_frac
    w_q = _USABLE_CM - w_ans
    grid.columns[0].width = Cm(w_q)
    grid.columns[1].width = Cm(w_ans)
    for row in grid.rows:
        set_row_min_height(row, row_h)
        row.cells[0].width = Cm(w_q)
        row.cells[1].width = Cm(w_ans)

    for idx, q in enumerate(problems):
        cq = grid.cell(idx, 0)
        ca = grid.cell(idx, 1)

        cq.vertical_alignment = WD_ALIGN_VERTICAL.TOP
        set_cell_margins(cq, end=120)
        pq = cq.paragraphs[0]
        pq.paragraph_format.space_after = Pt(2)
        add_run(pq, "Câu %d. " % (idx + 1), size=fsz, bold=True)
        add_run(pq, q, size=fsz)

        # o dap an: gach chan de hoc sinh viet ket qua
        ca.vertical_alignment = WD_ALIGN_VERTICAL.BOTTOM
        set_cell_borders(ca, bottom=True, sz=6, color="808080")
        set_cell_margins(ca, start=80, end=40)
        pa = ca.paragraphs[0]
        pa.alignment = WD_ALIGN_PARAGRAPH.LEFT
        add_run(pa, "Đáp số:", size=fsz - 1)


# ------------------------------------------------------------------ PHAN 2: trinh bay bai (o luoi)

def build_part2(doc, problems, cols=2, fsz=13, grid_rows=6, sq_cm=0.6):
    """De bai, ben duoi la luoi o vuong de hoc sinh trinh bay bai lam."""
    rows = math.ceil(len(problems) / cols)
    grid = doc.add_table(rows=rows, cols=cols)
    grid.alignment = WD_TABLE_ALIGNMENT.CENTER
    remove_table_borders(grid)
    set_table_layout_fixed(grid)

    cell_w = _USABLE_CM / cols
    for row in grid.rows:
        for cell in row.cells:
            cell.width = Cm(cell_w)

    for idx, q in enumerate(problems):
        r = idx % rows
        c = idx // rows
        cell = grid.cell(r, c)
        p0 = cell.paragraphs[0]
        p0.paragraph_format.space_after = Pt(4)
        add_run(p0, "%d)  %s" % (idx + 1, q), size=fsz)

        render_square_grid(cell, width_cm=cell_w - 0.4, n_rows=grid_rows, sq_cm=sq_cm)

        # thu gon doan trong tu dong sinh sau bang
        tail = cell.paragraphs[-1]
        tail.paragraph_format.space_before = Pt(0)
        tail.paragraph_format.space_after = Pt(6)
        rr = tail.add_run(""); rr.font.size = Pt(1)


# ------------------------------------------------------------------ dung ca phieu

def build_phieu_2phan(title, part1, part2, out,
                      instr_p1="Trả lời ngắn (ghi đáp số vào ô bên phải):",
                      instr_p2="Giải bài toán sau (trình bày bài giải vào ô li):",
                      p2_cols=1, p2_grid_rows=14, p2_sq_cm=0.6,
                      fsz=13):
    doc = Document()
    sec = doc.sections[0]
    sec.page_width = Mm(210); sec.page_height = Mm(297)
    sec.top_margin = sec.bottom_margin = Cm(1.1)
    sec.left_margin = sec.right_margin = Cm(_MARGIN_CM)
    st = doc.styles['Normal']; st.font.name = 'Times New Roman'; st.font.size = Pt(fsz)

    header_custom(doc, title)

    if part1:
        section_heading(doc, "Phần 1. " + instr_p1)
        build_part1(doc, part1, fsz=fsz)

    if part2:
        section_heading(doc, "Phần 2. " + instr_p2)
        build_part2(doc, part2, cols=p2_cols, fsz=fsz,
                    grid_rows=p2_grid_rows, sq_cm=p2_sq_cm)

    doc.save(out)
    print("Da tao:", out,
          "(Phan 1: %d cau, Phan 2: %d cau)" % (len(part1), len(part2)))
    return out


# ------------------------------------------------------------------ lay de tu data (tuy chon)

def from_data(level_id, sheet_no=1, n_part1=12, n_part2=6):
    """Lay de tu 2_Data/data_bai_tap.json: n_part1 cau dau -> Phan 1,
    n_part2 cau tiep -> Phan 2."""
    import json
    data = json.load(open(_DATA, encoding="utf-8"))
    lv = {l["level"]: l for l in data["levels"]}[level_id]
    cau = lv["to_drill"][sheet_no - 1]["cau_hoi"]
    part1 = [c["q"] for c in cau[:n_part1]]
    part2 = [c["q"] for c in cau[n_part1:n_part1 + n_part2]]
    title = "PHIẾU %s — %s" % (level_id, lv["noi_dung"].upper())
    return title, part1, part2


# ------------------------------------------------------------------ main

def main():
    ap = argparse.ArgumentParser(description="Tao phieu 2 phan (tra loi ngan + o luoi)")
    ap.add_argument("--level", help="Lay de tu data_bai_tap.json (vd: A3, C2, D2)")
    ap.add_argument("--sheet", type=int, default=1, help="So to (mac dinh 1)")
    ap.add_argument("-o", "--out", default=None, help="Ten file .docx dau ra")
    args = ap.parse_args()

    if args.level:
        title, part1, part2 = from_data(args.level, args.sheet)
        out = args.out or ("Phieu_2phan_%s.docx" % args.level)
        build_phieu_2phan(title, part1, part2, out)
    else:
        # PHIEU MAU (khong can data)
        title = "PHIẾU LUYỆN TẬP — TÌM HAI SỐ · GIẢI TOÁN"
        part1 = [
            "Tổng của hai số là 48, hiệu của hai số là 12. Tìm hai số đó.",
            "Hai số có tổng bằng 100 và hiệu bằng 24. Tìm hai số đó.",
            "Tổng của hai số là 84, số bé bằng ⅓ số lớn. Tìm hai số đó.",
            "Hai số có tổng bằng 45, tỉ số của hai số là ²⁄₃. Tìm hai số đó.",
            "Hiệu của hai số là 18, số lớn gấp 4 lần số bé. Tìm hai số đó.",
            "Trung bình cộng của hai số là 25, số lớn hơn số bé 10 đơn vị. Tìm hai số đó.",
        ]
        part2 = [
            "Một cửa hàng có hai thùng dầu chứa tất cả 96 lít. Thùng thứ nhất "
            "chứa nhiều hơn thùng thứ hai 16 lít. Hỏi mỗi thùng chứa bao nhiêu "
            "lít dầu?",
        ]
        out = args.out or os.path.join(_HERE, "Phieu_2phan_mau.docx")
        build_phieu_2phan(title, part1, part2, out)


if __name__ == "__main__":
    main()
