# -*- coding: utf-8 -*-
"""
Module tao phieu bai tap 2 PHAN (tu chua, khong phu thuoc 2_Data).

  PHAN 1 - TRA LOI NGAN:  de ben trai, o gach chan de dien dap so ben phai.
  PHAN 2 - TRINH BAY BAI: de bai, ben duoi la LUOI O VUONG (vo o li).

Trich tu make_phieu_2phan.py cua project, giu nguyen phong cach.
Ham chinh:  build_phieu_2phan(title, part1, part2, out, ...)
"""
import math
import re

from docx import Document
from docx.shared import Pt, Cm, Mm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ROW_HEIGHT_RULE, WD_ALIGN_VERTICAL
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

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


# ------------------------------------------------------------------ phan so (OMML)

# nhan dang phan so dang "6/7" (khong dinh vao so co dau cham/phay, khong dinh
# vao dau gach cua ngay thang vi cho do dung dau gach co khoang trang/gach duoi)
_FRAC_RE = re.compile(r'(?<![\d.,/])(\d{1,3})/(\d{1,3})(?![\d/])')


def _omml_run(text, size, bold=False, font_name="Times New Roman"):
    """Mot 'math run' (m:r) hien thi text nhu chu thuong (khong nghieng),
    dung font + co chu chi dinh."""
    r = OxmlElement('m:r')
    mrpr = OxmlElement('m:rPr')
    nor = OxmlElement('m:nor')          # normal text: khong in nghieng, dung font ke tiep
    mrpr.append(nor)
    r.append(mrpr)
    wrpr = OxmlElement('w:rPr')
    rf = OxmlElement('w:rFonts')
    rf.set(qn('w:ascii'), font_name); rf.set(qn('w:hAnsi'), font_name)
    rf.set(qn('w:cs'), font_name); wrpr.append(rf)
    if bold:
        wrpr.append(OxmlElement('w:b'))
    sz = OxmlElement('w:sz'); sz.set(qn('w:val'), str(int(size * 2))); wrpr.append(sz)
    szcs = OxmlElement('w:szCs'); szcs.set(qn('w:val'), str(int(size * 2))); wrpr.append(szcs)
    r.append(wrpr)
    t = OxmlElement('m:t')
    t.set(qn('xml:space'), 'preserve')
    t.text = text
    r.append(t)
    return r


def make_fraction(num, den, size, bold=False):
    """Tra ve phan tu <m:oMath> hien thi phan so xep tang num/den."""
    omath = OxmlElement('m:oMath')
    f = OxmlElement('m:f')
    fpr = OxmlElement('m:fPr')
    ctrl = OxmlElement('m:ctrlPr')
    fpr.append(ctrl)
    f.append(fpr)
    num_e = OxmlElement('m:num'); num_e.append(_omml_run(str(num), size, bold))
    den_e = OxmlElement('m:den'); den_e.append(_omml_run(str(den), size, bold))
    f.append(num_e); f.append(den_e)
    omath.append(f)
    return omath


def add_rich(paragraph, text, size=12, bold=False, font_name="Times New Roman"):
    """Them text vao paragraph, tu dong chuyen "a/b" thanh phan so xep tang.
    Cac phan con lai la run thuong."""
    pos = 0
    found = False
    for m in _FRAC_RE.finditer(text):
        found = True
        if m.start() > pos:
            add_run(paragraph, text[pos:m.start()], size=size, bold=bold, font_name=font_name)
        paragraph._p.append(make_fraction(m.group(1), m.group(2), size, bold))
        pos = m.end()
    if not found:
        add_run(paragraph, text, size=size, bold=bold, font_name=font_name)
        return
    if pos < len(text):
        add_run(paragraph, text[pos:], size=size, bold=bold, font_name=font_name)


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


# ------------------------------------------------------------------ PHAN 1

def build_part1(doc, problems, fsz=13, ans_frac=0.2, row_h=1.4):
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
        add_rich(pq, q, size=fsz)

        ca.vertical_alignment = WD_ALIGN_VERTICAL.BOTTOM
        set_cell_borders(ca, bottom=True, sz=6, color="808080")
        set_cell_margins(ca, start=80, end=40)
        pa = ca.paragraphs[0]
        pa.alignment = WD_ALIGN_PARAGRAPH.LEFT
        add_run(pa, "Đáp số:", size=fsz - 1)


# ------------------------------------------------------------------ PHAN 2

def build_part2(doc, problems, cols=1, fsz=13, grid_rows=6, sq_cm=0.6):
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
        add_run(p0, "%d)  " % (idx + 1), size=fsz)
        add_rich(p0, q, size=fsz)

        render_square_grid(cell, width_cm=cell_w - 0.4, n_rows=grid_rows, sq_cm=sq_cm)

        tail = cell.paragraphs[-1]
        tail.paragraph_format.space_before = Pt(0)
        tail.paragraph_format.space_after = Pt(6)
        rr = tail.add_run(""); rr.font.size = Pt(1)


# ------------------------------------------------------------------ dung ca phieu

def build_phieu_2phan(title, part1, part2, out,
                      instr_p1="Trả lời ngắn (ghi đáp số vào ô bên phải):",
                      instr_p2="Giải bài toán sau (trình bày bài giải vào ô li):",
                      ten_truong="Talent Math",
                      p2_cols=1, p2_grid_rows=14, p2_sq_cm=0.6,
                      fsz=13):
    doc = Document()
    sec = doc.sections[0]
    sec.page_width = Mm(210); sec.page_height = Mm(297)
    sec.top_margin = sec.bottom_margin = Cm(1.1)
    sec.left_margin = sec.right_margin = Cm(_MARGIN_CM)
    st = doc.styles['Normal']; st.font.name = 'Times New Roman'; st.font.size = Pt(fsz)

    header_custom(doc, title, ten_truong=ten_truong)

    if part1:
        section_heading(doc, "Phần 1. " + instr_p1)
        build_part1(doc, part1, fsz=fsz)

    if part2:
        section_heading(doc, "Phần 2. " + instr_p2)
        build_part2(doc, part2, cols=p2_cols, fsz=fsz,
                    grid_rows=p2_grid_rows, sq_cm=p2_sq_cm)

    doc.save(out)
    return out
