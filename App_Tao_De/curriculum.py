# -*- coding: utf-8 -*-
"""
Thu vien DE ON THEO KY cho Toan tieu hoc lop 3, 4, 5.

Moi de gom:  10 CAU TRA LOI NGAN  +  2 BAI TU LUAN (1 giai toan loi van, 1 tinh toan).
Noi dung bam theo trong tam tung giai doan:
    GK1 - giua ky 1 | CK1 - cuoi ky 1 | GK2 - giua ky 2 | CK2 - cuoi ky 2 | HE - on he

Ham chinh:  tao_de_on(lop, ky, seed) -> {"title","part1"(10),"part2"(2)}
            danh_muc_ky() -> danh sach lop/ky de app hien thi.

Luu y: de duoc thiet ke well-posed (chia het, cung tinh chan le, ti so chia het...).
Phong cach so lieu theo kieu Viet Nam (dau cham phan nghin, dau phay thap phan).
"""
import random
from functools import partial

from generators import _fmt, _fmt_dec, TENNGUOI, TENVAT, DVDO

R = random.Random  # alias


def _ri(rng, a, b):
    return rng.randint(a, b)


def _ps(n, d):
    return f"{n}/{d}"


# ============================================================ ATOMS: LOP 3

def a3_doc_so(rng, mx=1000):
    if mx <= 1000:
        ng = _ri(rng, 1, 9); tr = _ri(rng, 0, 9); ch = _ri(rng, 0, 9); dv = _ri(rng, 0, 9)
        parts = [f"{ng} nghìn", f"{tr} trăm", f"{ch} chục", f"{dv} đơn vị"]
    elif mx <= 10000:
        ng = _ri(rng, 1, 9); tr = _ri(rng, 0, 9); ch = _ri(rng, 0, 9); dv = _ri(rng, 0, 9)
        parts = [f"{ng} nghìn", f"{tr} trăm", f"{ch} chục", f"{dv} đơn vị"]
    else:
        cn = _ri(rng, 1, 9); ng = _ri(rng, 0, 9); tr = _ri(rng, 0, 9); ch = _ri(rng, 0, 9); dv = _ri(rng, 0, 9)
        parts = [f"{cn} chục nghìn", f"{ng} nghìn", f"{tr} trăm", f"{ch} chục", f"{dv} đơn vị"]
    return "Viết số gồm: " + ", ".join(parts) + "."


def a3_so_sanh(rng, mx=1000):
    a = _ri(rng, mx // 2, mx); b = a + rng.choice([-3, -2, -1, 0, 1, 2, 3, 30, -30])
    b = max(0, b)
    return f"Điền dấu >, <, = thích hợp:   {_fmt(a)} … {_fmt(b)}"


def a3_cong_tru(rng, mx=1000):
    a = _ri(rng, mx // 3, mx); b = _ri(rng, mx // 5, mx)
    if rng.random() < 0.5:
        return f"{_fmt(a)} + {_fmt(b)} = …"
    if a < b:
        a, b = b, a
    return f"{_fmt(a)} − {_fmt(b)} = …"


def a3_nhan1(rng):
    a = _ri(rng, 12, 199); b = _ri(rng, 2, 9)
    return f"{a} × {b} = …"


def a3_chia1(rng, du=False):
    b = _ri(rng, 2, 9); q = _ri(rng, 11, 99)
    r = _ri(rng, 1, b - 1) if du else 0
    return f"{b * q + r} : {b} = …"


def a3_tim_x(rng):
    t = rng.choice(["+", "−", "×", ":"])
    if t == "+":
        b = _ri(rng, 100, 400); res = _ri(rng, 500, 900)
        return f"Tìm x:   x + {b} = {res}"
    if t == "−":
        b = _ri(rng, 100, 300); res = _ri(rng, 100, 400)
        return f"Tìm x:   x − {b} = {res}"
    if t == "×":
        b = _ri(rng, 2, 9); res = b * _ri(rng, 10, 90)
        return f"Tìm x:   x × {b} = {res}"
    b = _ri(rng, 2, 9); q = _ri(rng, 10, 90)
    return f"Tìm x:   x : {b} = {q}"


def a3_gap_giam(rng):
    if rng.random() < 0.5:
        a = _ri(rng, 6, 40); k = _ri(rng, 2, 9)
        return f"Gấp {a} lên {k} lần được số nào?"
    k = _ri(rng, 2, 9); a = k * _ri(rng, 3, 12)
    return f"Giảm {a} đi {k} lần được số nào?"


def a3_chu_vi(rng):
    if rng.random() < 0.5:
        d = _ri(rng, 6, 40); r = _ri(rng, 3, d - 1)
        return f"Tính chu vi hình chữ nhật có chiều dài {d} cm, chiều rộng {r} cm."
    a = _ri(rng, 4, 30)
    return f"Tính chu vi hình vuông có cạnh {a} cm."


def a3_dien_tich(rng):
    if rng.random() < 0.5:
        d = _ri(rng, 5, 20); r = _ri(rng, 3, d - 1)
        return f"Tính diện tích hình chữ nhật có chiều dài {d} cm, chiều rộng {r} cm."
    a = _ri(rng, 3, 15)
    return f"Tính diện tích hình vuông có cạnh {a} cm."


def a3_doi_do_dai(rng):
    opt = rng.choice([("m", "cm", 100), ("dm", "cm", 10), ("cm", "mm", 10), ("km", "m", 1000)])
    k = _ri(rng, 2, 9)
    return f"{k} {opt[0]} = … {opt[1]}"


def a3_doi_kl(rng):
    if rng.random() < 0.5:
        k = _ri(rng, 2, 9)
        return f"{k} kg = … g"
    k = _ri(rng, 2, 9)
    return f"{k}000 g = … kg"


def a3_lam_tron(rng):
    n = _ri(rng, 1000, 99999); hang = rng.choice(["trăm", "nghìn"])
    return f"Làm tròn số {_fmt(n)} đến hàng {hang}."


def a3_tien(rng):
    a = _ri(rng, 2, 9) * 1000; b = _ri(rng, 1, 5) * 1000
    return f"Mua một quyển vở hết {_fmt(a)} đồng, đưa người bán {_fmt(a + b)} đồng thì được trả lại bao nhiêu đồng?"


# ---- LOI VAN lop 3
def w3_gap_giam(rng):
    ten = rng.choice(TENNGUOI); vat = rng.choice(TENVAT)
    a = _ri(rng, 12, 40); k = _ri(rng, 2, 5)
    return (f"{ten} hái được {a} quả {vat}, số quả của Mai hái được gấp {k} lần của {ten}. "
            f"Hỏi cả hai bạn hái được tất cả bao nhiêu quả {vat}?")


def w3_rut_ve_don_vi(rng):
    vat = rng.choice(TENVAT); dv = rng.choice(["hộp", "túi", "thùng"])
    k1 = _ri(rng, 2, 6); moi = _ri(rng, 4, 12); k2 = _ri(rng, 3, 8)
    return (f"Có {k1} {dv} {vat} như nhau chứa tất cả {k1 * moi} kg. "
            f"Hỏi {k2} {dv} {vat} như thế chứa bao nhiêu ki-lô-gam?")


def w3_hai_phep_tinh(rng):
    a = _ri(rng, 120, 400); b = _ri(rng, 20, 80); k = _ri(rng, 2, 4)
    return (f"Một cửa hàng buổi sáng bán được {a} kg gạo, buổi chiều bán được ít hơn "
            f"buổi sáng {b} kg. Hỏi cả hai buổi cửa hàng bán được bao nhiêu ki-lô-gam gạo?")


# ---- TINH TOAN lop 3
def c3_bieu_thuc(rng):
    a = _ri(rng, 20, 120); b = _ri(rng, 3, 9); c = _ri(rng, 2, 9)
    forms = [
        f"{a} + {b} × {c}",
        f"({a} + {_ri(rng,10,90)}) × {c}",
        f"{a * c} : {c} + {b * c}",
        f"{a} × {c} − {b} × {c}",
    ]
    return "Tính giá trị của biểu thức:   " + rng.choice(forms)


def c3_dat_tinh(rng):
    a = _ri(rng, 234, 987); b = _ri(rng, 123, min(a, 900)); c = _ri(rng, 12, 199); d = _ri(rng, 2, 9)
    return f"Đặt tính rồi tính:   a) {_fmt(a)} + {_fmt(b)}    b) {c} × {d}"


# ============================================================ ATOMS: LOP 4

def a4_doc_so(rng):
    tr = _ri(rng, 1, 9); cn = _ri(rng, 0, 9); ng = _ri(rng, 0, 9); t = _ri(rng, 0, 9); c = _ri(rng, 0, 9)
    return (f"Viết số gồm: {tr} triệu, {cn} trăm nghìn, {ng} nghìn, {t} trăm, {c} chục.")


def a4_so_sanh(rng):
    a = _ri(rng, 100000, 9999999); b = a + rng.choice([-1000, -100, -10, 0, 10, 100, 1000])
    return f"Điền dấu >, <, =:   {_fmt(a)} … {_fmt(b)}"


def a4_tbc(rng):
    xs = [_ri(rng, 20, 200) for _ in range(rng.choice([2, 3]))]
    return f"Tìm trung bình cộng của các số: {', '.join(map(str, xs))}."


def a4_doi_dv(rng):
    opt = rng.choice([
        ("yến", "kg", 10), ("tạ", "kg", 100), ("tấn", "kg", 1000),
        ("giờ", "phút", 60), ("phút", "giây", 60), ("thế kỉ", "năm", 100),
    ])
    k = _ri(rng, 2, 9)
    return f"{k} {opt[0]} = … {opt[1]}"


def a4_bieu_thuc_chu(rng):
    a = _ri(rng, 3, 12); b = _ri(rng, 2, 20); m = _ri(rng, 2, 9)
    return f"Tính giá trị biểu thức a × {m} + b với a = {a}, b = {b}."


def a4_chia_het(rng):
    d = rng.choice([2, 3, 5, 9]); xs = sorted(_ri(rng, 100, 999) for _ in range(4))
    return f"Trong các số {', '.join(map(str, xs))}, những số nào chia hết cho {d}?"


def a4_rut_gon(rng):
    k = _ri(rng, 2, 6); n = _ri(rng, 1, 6); d = _ri(rng, n + 1, 9)
    return f"Rút gọn phân số {_ps(n * k, d * k)}."


def a4_quy_dong(rng):
    d1 = _ri(rng, 3, 6); d2 = _ri(rng, 3, 8)
    while d2 == d1:
        d2 = _ri(rng, 3, 8)
    return f"Quy đồng mẫu số hai phân số {_ps(_ri(rng,1,d1-1), d1)} và {_ps(_ri(rng,1,d2-1), d2)}."


def a4_so_sanh_ps(rng):
    d1 = _ri(rng, 3, 9); d2 = _ri(rng, 3, 9)
    return f"So sánh hai phân số {_ps(_ri(rng,1,d1-1), d1)} và {_ps(_ri(rng,1,d2-1), d2)}."


def a4_cong_tru_ps(rng):
    d = _ri(rng, 3, 12); n1 = _ri(rng, 1, d - 1); n2 = _ri(rng, 1, d - 1)
    op = rng.choice(["+", "−"])
    if op == "−" and n1 < n2:
        n1, n2 = n2, n1
    return f"{_ps(n1, d)} {op} {_ps(n2, d)} = …"


def a4_nhan_chia_ps(rng):
    d1 = _ri(rng, 3, 9); d2 = _ri(rng, 3, 9); n1 = _ri(rng, 1, d1 - 1); n2 = _ri(rng, 1, d2 - 1)
    return f"{_ps(n1, d1)} {rng.choice(['×', ':'])} {_ps(n2, d2)} = …"


def a4_ps_cua_so(rng):
    d = _ri(rng, 2, 6); n = _ri(rng, 1, d - 1); so = d * _ri(rng, 3, 20)
    return f"Tìm {_ps(n, d)} của {so}."


def a4_dt_hbh_thoi(rng):
    if rng.random() < 0.5:
        a = _ri(rng, 6, 24); h = _ri(rng, 4, 15)
        return f"Tính diện tích hình bình hành có độ dài đáy {a} cm và chiều cao {h} cm."
    m = _ri(rng, 4, 16) * 2; n = _ri(rng, 3, 12) * 2
    return f"Tính diện tích hình thoi có độ dài hai đường chéo {m} cm và {n} cm."


def a4_lam_tron(rng):
    n = _ri(rng, 10000, 999999)
    hang = rng.choice(["nghìn", "chục nghìn", "trăm nghìn"])
    return f"Làm tròn số {_fmt(n)} đến hàng {hang}."


def a4_dat_tinh(rng):
    if rng.random() < 0.5:
        a = _ri(rng, 10000, 99999); b = _ri(rng, 1000, 9999)
        op = rng.choice(["+", "−"])
        if op == "−" and a < b:
            a, b = b, a
        return f"Đặt tính rồi tính:   {_fmt(a)} {op} {_fmt(b)}"
    a = _ri(rng, 123, 9999); b = _ri(rng, 12, 99)
    if rng.random() < 0.5:
        return f"Đặt tính rồi tính:   {_fmt(a)} × {b}"
    return f"Đặt tính rồi tính:   {_fmt(a * b)} : {b}"


# ---- LOI VAN lop 4
def w4_tong_hieu(rng):
    be = _ri(rng, 20, 120); hieu = _ri(rng, 8, 60); lon = be + hieu; tong = be + lon
    return (f"Hai lớp 4A và 4B trồng được tất cả {tong} cây, lớp 4A trồng nhiều hơn "
            f"lớp 4B là {hieu} cây. Hỏi mỗi lớp trồng được bao nhiêu cây?")


def w4_tong_ti(rng):
    b = _ri(rng, 3, 6); a = _ri(rng, 2, b - 1); k = _ri(rng, 5, 15); tong = (a + b) * k
    return (f"Một mảnh vườn hình chữ nhật có tổng chiều dài và chiều rộng là {tong} m, "
            f"chiều rộng bằng {_ps(a, b)} chiều dài. Tính chiều dài và chiều rộng mảnh vườn.")


def w4_hieu_ti(rng):
    a = _ri(rng, 2, 3); b = a + _ri(rng, 1, 3); k = _ri(rng, 6, 18); hieu = (b - a) * k
    return (f"Hiệu của hai số là {hieu}, số bé bằng {_ps(a, b)} số lớn. Tìm hai số đó.")


# ---- TINH TOAN lop 4
def c4_thuan_tien(rng):
    pair = rng.choice([(4, 25), (5, 2), (8, 125), (2, 50)])
    x = _ri(rng, 11, 89)
    a = _ri(rng, 12, 39); b = _ri(rng, 2, 7); c = 10 - b
    forms = [
        f"{pair[0]} × {x} × {pair[1]}",
        f"{a} × {b} + {a} × {c}",
        f"{a} × 9 + {a}",
    ]
    return "Tính bằng cách thuận tiện nhất:   " + rng.choice(forms)


def c4_bieu_thuc(rng):
    a = _ri(rng, 120, 900); b = _ri(rng, 12, 40); c = _ri(rng, 2, 9)
    return "Tính giá trị của biểu thức:   " + rng.choice([
        f"{_fmt(a)} + {b} × {c}",
        f"({_fmt(a)} − {b * c}) : {c}",
        f"{b} × {c} + {_fmt(a)} : {rng.choice([2,3,4,5])}",
    ])


# ============================================================ ATOMS: LOP 5

def a5_doc_stp(rng):
    dv = _ri(rng, 0, 99); pm = _ri(rng, 0, 9); pt = _ri(rng, 0, 9)
    return f"Viết số thập phân gồm: {dv} đơn vị, {pm} phần mười, {pt} phần trăm."


def a5_so_sanh_stp(rng):
    a = round(rng.uniform(1, 99), 2); b = round(a + rng.choice([-0.1, -0.01, 0, 0.01, 0.1, 1]), 2)
    return f"Điền dấu >, <, =:   {_fmt_dec(a)} … {_fmt_dec(b)}"


def a5_cong_tru_stp(rng):
    a = round(rng.uniform(1, 99), 2); b = round(rng.uniform(1, 99), 2); op = rng.choice(["+", "−"])
    if op == "−" and a < b:
        a, b = b, a
    return f"{_fmt_dec(a)} {op} {_fmt_dec(b)} = …"


def a5_nhan_chia_stp(rng):
    if rng.random() < 0.5:
        a = round(rng.uniform(1, 40), 1); b = round(rng.uniform(1.1, 9.9), 1)
        return f"{_fmt_dec(a,1)} × {_fmt_dec(b,1)} = …"
    b = round(rng.uniform(1.1, 9.9), 1); q = round(rng.uniform(2, 30), 1); a = round(b * q, 2)
    return f"{_fmt_dec(a)} : {_fmt_dec(b,1)} = …"


def a5_doi_dv_stp(rng):
    opt = rng.choice([("m", "cm", 100), ("kg", "g", 1000), ("m", "dm", 10), ("km", "m", 1000), ("tấn", "kg", 1000)])
    a = _ri(rng, 1, 9); b = _ri(rng, 1, 9)
    return f"{a},{b} {opt[0]} = … {opt[1]}"


def a5_ti_so_pt(rng):
    t = rng.choice(["timpt", "timgiatri", "timso"])
    if t == "timpt":
        a = _ri(rng, 10, 90); b = _ri(rng, 100, 400)
        return f"Tìm tỉ số phần trăm của {a} và {b}."
    if t == "timgiatri":
        p = rng.choice([10, 15, 20, 25, 30, 40, 50, 75]); base = _ri(rng, 2, 20) * 100
        return f"Tìm {p}% của {_fmt(base)}."
    p = rng.choice([20, 25, 40, 50]); base = _ri(rng, 2, 20) * 100
    return f"Biết {p}% của một số là {_fmt(base)}. Tìm số đó."


def a5_hinh_phang(rng):
    t = rng.choice(["tg", "thang", "tron"])
    if t == "tg":
        a = _ri(rng, 6, 30); h = _ri(rng, 4, 20)
        return f"Tính diện tích hình tam giác có đáy {a} cm và chiều cao {h} cm."
    if t == "thang":
        a = _ri(rng, 8, 24); b = _ri(rng, 5, a - 1); h = _ri(rng, 4, 16)
        return f"Tính diện tích hình thang có đáy lớn {a} cm, đáy bé {b} cm, chiều cao {h} cm."
    r = _ri(rng, 2, 12)
    return f"Tính chu vi và diện tích hình tròn có bán kính {r} cm."


def a5_the_tich(rng):
    if rng.random() < 0.5:
        a = _ri(rng, 3, 15)
        return f"Tính thể tích hình lập phương có cạnh {a} cm."
    d = _ri(rng, 4, 15); r = _ri(rng, 3, d - 1); c = _ri(rng, 2, 10)
    return f"Tính thể tích hình hộp chữ nhật có chiều dài {d} cm, rộng {r} cm, cao {c} cm."


def a5_so_do_tg(rng):
    h1 = _ri(rng, 1, 4); p1 = _ri(rng, 10, 55); h2 = _ri(rng, 1, 3); p2 = _ri(rng, 10, 55)
    return f"{h1} giờ {p1} phút + {h2} giờ {p2} phút = …"


def a5_van_toc(rng):
    t = rng.choice(["v", "s", "t"])
    if t == "v":
        v = _ri(rng, 4, 15); s = v * _ri(rng, 2, 6)
        return f"Một người đi xe đạp {s} km hết {s // v} giờ. Tính vận tốc của người đó."
    if t == "s":
        v = _ri(rng, 30, 60); h = _ri(rng, 2, 5)
        return f"Một ô tô đi với vận tốc {v} km/giờ trong {h} giờ. Tính quãng đường đi được."
    v = _ri(rng, 30, 60); h = _ri(rng, 2, 5); s = v * h
    return f"Một ô tô đi quãng đường {s} km với vận tốc {v} km/giờ. Tính thời gian đi."


def a5_hon_so(rng):
    d = _ri(rng, 2, 9)
    t = rng.choice(["doips", "doihs", "tinh"])
    if t == "doips":
        ng = _ri(rng, 1, 6); tu = _ri(rng, 1, d - 1)
        return f"Viết hỗn số {ng} {_ps(tu, d)} dưới dạng phân số."
    if t == "doihs":
        ng = _ri(rng, 1, 6); tu = ng * d + _ri(rng, 1, d - 1)
        return f"Viết phân số {_ps(tu, d)} dưới dạng hỗn số."
    n1 = _ri(rng, 1, 4); t1 = _ri(rng, 1, d - 1); n2 = _ri(rng, 1, 4); t2 = _ri(rng, 1, d - 1)
    op = rng.choice(["+", "−"])
    if op == "−" and (n1, t1) < (n2, t2):
        n1, t1, n2, t2 = n2, t2, n1, t1
    return f"{n1} {_ps(t1, d)} {op} {n2} {_ps(t2, d)} = …"


def a5_lam_tron_stp(rng):
    x = round(rng.uniform(1, 99), 2)
    hang = rng.choice(["đơn vị", "phần mười"])
    return f"Làm tròn số {_fmt_dec(x)} đến hàng {hang}."


def a5_nhan_chia_10(rng):
    x = round(rng.uniform(1, 999), 2)
    mul = rng.choice(["10", "100", "1000", "0,1", "0,01"])
    op = rng.choice(["×", ":"])
    return f"{_fmt_dec(x)} {op} {mul} = …"


def a5_doi_dv_dt(rng):
    a = _ri(rng, 1, 9)
    if rng.random() < 0.5:
        return f"{a} ha = … m²"
    return f"{a} km² = … ha"


def a5_dtxq_hop(rng):
    if rng.random() < 0.5:
        a = _ri(rng, 5, 20); b = _ri(rng, 4, 15); c = _ri(rng, 3, 12)
        return (f"Tính diện tích xung quanh và diện tích toàn phần của hình hộp chữ nhật "
                f"có chiều dài {a} cm, rộng {b} cm, cao {c} cm.")
    a = _ri(rng, 3, 12)
    return f"Tính diện tích toàn phần của hình lập phương có cạnh {a} cm."


def a5_thoi_gian(rng):
    t = rng.choice(["cong", "tru", "nhan", "chia"])
    if t == "cong":
        h1 = _ri(rng, 1, 5); p1 = _ri(rng, 1, 59); h2 = _ri(rng, 1, 4); p2 = _ri(rng, 1, 59)
        return f"{h1} giờ {p1} phút + {h2} giờ {p2} phút = …"
    if t == "tru":
        h1 = _ri(rng, 5, 10); p1 = _ri(rng, 10, 59); h2 = _ri(rng, 1, 4); p2 = _ri(rng, 1, p1)
        return f"{h1} giờ {p1} phút − {h2} giờ {p2} phút = …"
    if t == "nhan":
        h = _ri(rng, 1, 4); p = _ri(rng, 1, 50); k = _ri(rng, 2, 5)
        return f"{h} giờ {p} phút × {k} = …"
    k = _ri(rng, 2, 5); h = _ri(rng, 2, 20)
    return f"{h * k} giờ : {k} = …"


def a5_tong_hieu_ti(rng):
    a = _ri(rng, 2, 5); b = _ri(rng, 2, 5)
    while b == a:
        b = _ri(rng, 2, 5)
    k = _ri(rng, 4, 12)
    if rng.random() < 0.5:
        tong = (a + b) * k
        return f"Hai số có tổng bằng {tong}, tỉ số của hai số là {_ps(a, b)}. Tìm hai số đó."
    hieu = abs(a - b) * k
    return f"Hai số có hiệu bằng {hieu}, tỉ số của hai số là {_ps(a, b)}. Tìm hai số đó."


def a5_ti_le_ban_do(rng):
    ratio = rng.choice([100, 500, 1000, 2000])
    cm = _ri(rng, 2, 15)
    return (f"Trên bản đồ tỉ lệ 1 : {_fmt(ratio)}, một đoạn thẳng đo được {cm} cm. "
            f"Tính độ dài thật của đoạn thẳng đó (theo mét).")


# ---- LOI VAN lop 5
def w5_tile(rng):
    k1 = _ri(rng, 2, 5); tong = k1 * _ri(rng, 8, 20); k2 = _ri(rng, 6, 12)
    return (f"May {k1} bộ quần áo như nhau hết {tong} m vải. Hỏi may {k2} bộ quần áo "
            f"như thế cần bao nhiêu mét vải?")


def w5_phan_tram(rng):
    vat = rng.choice(TENVAT); p = rng.choice([10, 15, 20, 25, 40]); base = _ri(rng, 2, 20) * 100
    return (f"Một cửa hàng có {_fmt(base)} kg {vat}. Buổi sáng bán được {p}% số {vat} đó. "
            f"Hỏi buổi sáng cửa hàng bán được bao nhiêu ki-lô-gam và còn lại bao nhiêu ki-lô-gam {vat}?")


def w5_hinh(rng):
    a = _ri(rng, 8, 24); b = _ri(rng, 5, a - 1); h = _ri(rng, 4, 14)
    return (f"Một thửa ruộng hình thang có đáy lớn {a} m, đáy bé {b} m và chiều cao {h} m. "
            f"Trung bình mỗi mét vuông thu được 2 kg thóc. Hỏi cả thửa ruộng thu được bao nhiêu ki-lô-gam thóc?")


def w5_chuyen_dong(rng):
    v = _ri(rng, 35, 60); h = _ri(rng, 2, 4); s = v * h
    return (f"Một ô tô khởi hành lúc 7 giờ và đi được quãng đường {s} km với vận tốc "
            f"{v} km/giờ. Hỏi ô tô đến nơi lúc mấy giờ?")


# ---- TINH TOAN lop 5
def c5_bieu_thuc(rng):
    a = round(rng.uniform(2, 40), 1); b = round(rng.uniform(1, 20), 1); c = round(rng.uniform(1.1, 5), 1)
    return "Tính giá trị của biểu thức:   " + rng.choice([
        f"{_fmt_dec(a,1)} + {_fmt_dec(b,1)} × {_fmt_dec(c,1)}",
        f"({_fmt_dec(a,1)} − {_fmt_dec(b,1)}) × {_fmt_dec(c,1)}",
        f"{_fmt_dec(a,1)} × {_fmt_dec(c,1)} + {_fmt_dec(b,1)}",
    ])


def c5_thuan_tien(rng):
    a = round(rng.uniform(2, 20), 1); b = _ri(rng, 2, 8); c = 10 - b
    return "Tính bằng cách thuận tiện nhất:   " + rng.choice([
        f"{_fmt_dec(a,1)} × {b} + {_fmt_dec(a,1)} × {c}",
        f"{_fmt_dec(a,1)} × 4 × 2,5",
        f"{_fmt_dec(a,1)} × 8 × 1,25",
    ])


# ============================================================ BAN DO CHUONG TRINH

# moi entry: (ten_ky, [pool cau ngan], loi_van_gen, tinh_toan_gen)
CURRICULUM = {
    # ---------- LOP 3
    (3, "GK1"): ("Ôn giữa học kì 1", [
        partial(a3_cong_tru, mx=1000), a3_nhan1, partial(a3_chia1, du=False),
        a3_tim_x, a3_gap_giam, partial(a3_so_sanh, mx=1000), a3_doi_do_dai, a3_chu_vi,
    ], w3_gap_giam, c3_bieu_thuc),

    (3, "CK1"): ("Ôn cuối học kì 1", [
        a3_nhan1, partial(a3_chia1, du=True), a3_tim_x, a3_gap_giam,
        a3_chu_vi, a3_doi_kl, partial(a3_cong_tru, mx=1000), a3_doi_do_dai,
    ], w3_rut_ve_don_vi, c3_bieu_thuc),

    (3, "GK2"): ("Ôn giữa học kì 2", [
        partial(a3_doc_so, mx=10000), partial(a3_so_sanh, mx=10000),
        partial(a3_cong_tru, mx=10000), a3_nhan1, partial(a3_chia1, du=True),
        a3_dien_tich, a3_tim_x, a3_doi_do_dai,
    ], w3_hai_phep_tinh, c3_dat_tinh),

    (3, "CK2"): ("Ôn cuối học kì 2", [
        partial(a3_doc_so, mx=100000), partial(a3_so_sanh, mx=100000),
        partial(a3_cong_tru, mx=100000), a3_nhan1, partial(a3_chia1, du=True),
        a3_lam_tron, a3_tien, a3_dien_tich,
    ], w3_rut_ve_don_vi, c3_dat_tinh),

    (3, "HE"): ("Ôn hè (lên lớp 4)", [
        partial(a3_doc_so, mx=100000), partial(a3_so_sanh, mx=100000),
        partial(a3_cong_tru, mx=100000), a3_nhan1, partial(a3_chia1, du=True),
        a3_tim_x, a3_gap_giam, a3_chu_vi, a3_dien_tich, a3_doi_do_dai, a3_doi_kl,
    ], w3_hai_phep_tinh, c3_bieu_thuc),

    # ---------- LOP 4
    # GK1: so co nhieu chu so, lam tron, so sanh, doi don vi, bieu thuc chu, TBC
    (4, "GK1"): ("Ôn giữa học kì 1", [
        a4_doc_so, a4_so_sanh, a4_lam_tron, a4_tbc, a4_doi_dv, a4_bieu_thuc_chu,
    ], w4_tong_hieu, c4_bieu_thuc),

    # CK1: them phep cong tru so lon (dat tinh), tong-hieu, chia het, hbh-thoi
    (4, "CK1"): ("Ôn cuối học kì 1", [
        a4_so_sanh, a4_lam_tron, a4_dat_tinh, a4_tbc, a4_doi_dv,
        a4_bieu_thuc_chu, a4_chia_het, a4_dt_hbh_thoi,
    ], w4_tong_hieu, c4_thuan_tien),

    # GK2: nhan chia so lon, phan so (rut gon, quy dong, so sanh, cong tru)
    (4, "GK2"): ("Ôn giữa học kì 2", [
        a4_dat_tinh, a4_chia_het, a4_rut_gon, a4_quy_dong, a4_so_sanh_ps, a4_cong_tru_ps,
    ], w4_tong_ti, c4_bieu_thuc),

    # CK2: du 4 phep tinh phan so, tim phan so cua so, hbh-thoi
    (4, "CK2"): ("Ôn cuối học kì 2", [
        a4_rut_gon, a4_cong_tru_ps, a4_nhan_chia_ps, a4_ps_cua_so, a4_dt_hbh_thoi, a4_so_sanh_ps,
    ], w4_tong_ti, c4_thuan_tien),

    (4, "HE"): ("Ôn hè (lên lớp 5)", [
        a4_so_sanh, a4_lam_tron, a4_dat_tinh, a4_tbc, a4_doi_dv, a4_rut_gon,
        a4_quy_dong, a4_cong_tru_ps, a4_nhan_chia_ps, a4_ps_cua_so, a4_chia_het,
    ], w4_hieu_ti, c4_bieu_thuc),

    # ---------- LOP 5
    # GK1 (den tuan ~9): on phan so + HON SO (Bai 7), so thap phan: khai niem,
    #                     so sanh, viet so do dang STP, lam tron STP
    (5, "GK1"): ("Ôn giữa học kì 1", [
        a4_rut_gon, a4_cong_tru_ps, a4_nhan_chia_ps, a5_hon_so,
        a5_doc_stp, a5_so_sanh_stp, a5_doi_dv_stp, a5_lam_tron_stp,
    ], w5_tile, c5_bieu_thuc),

    # CK1 (het HK1): 4 phep tinh STP, nhan chia 10-0,1, don vi dien tich (ha, km2),
    #                hinh tam giac - thang - tron (Chu de 5)
    (5, "CK1"): ("Ôn cuối học kì 1", [
        a5_cong_tru_stp, a5_nhan_chia_stp, a5_nhan_chia_10, a5_so_sanh_stp,
        a5_doi_dv_stp, a5_doi_dv_dt, a5_hinh_phang, a5_hon_so,
    ], w5_hinh, c5_bieu_thuc),

    # GK2 (dau HK2): ti so - ti so phan tram, ti le ban do, tong-ti/hieu-ti,
    #                the tich va DTXQ/DTTP hinh hop - lap phuong
    (5, "GK2"): ("Ôn giữa học kì 2", [
        a5_ti_so_pt, a5_ti_le_ban_do, a5_tong_hieu_ti, a5_the_tich,
        a5_dtxq_hop, a5_nhan_chia_stp, a5_hinh_phang,
    ], w5_phan_tram, c5_bieu_thuc),

    # CK2 (het HK2): so do thoi gian (4 phep), van toc - quang duong - thoi gian,
    #                on the tich, ti so phan tram
    (5, "CK2"): ("Ôn cuối học kì 2", [
        a5_the_tich, a5_dtxq_hop, a5_van_toc, a5_thoi_gian,
        a5_ti_so_pt, a5_tong_hieu_ti, a5_hinh_phang,
    ], w5_chuyen_dong, c5_thuan_tien),

    (5, "HE"): ("Ôn hè (lên lớp 6)", [
        a5_cong_tru_stp, a5_nhan_chia_stp, a5_nhan_chia_10, a5_ti_so_pt,
        a5_hinh_phang, a5_the_tich, a5_van_toc, a5_thoi_gian,
        a5_hon_so, a5_tong_hieu_ti, a4_nhan_chia_ps,
    ], w5_phan_tram, c5_bieu_thuc),
}

KY_TEN = {"GK1": "GIỮA HỌC KÌ 1", "CK1": "CUỐI HỌC KÌ 1",
          "GK2": "GIỮA HỌC KÌ 2", "CK2": "CUỐI HỌC KÌ 2", "HE": "ÔN HÈ"}
KY_ORDER = ["GK1", "CK1", "GK2", "CK2", "HE"]


def _sample(pool, n, rng):
    seen, guard = [], 0
    while len(seen) < n and guard < n * 60:
        q = rng.choice(pool)(rng)
        if q not in seen:
            seen.append(q)
        guard += 1
    # neu pool qua nho, cho phep lap lai de du so luong
    while len(seen) < n:
        seen.append(rng.choice(pool)(rng))
    return seen[:n]


def tao_de_on(lop, ky, seed=None, n_ngan=10):
    key = (int(lop), ky)
    if key not in CURRICULUM:
        raise KeyError(f"Không có đề: lớp {lop} - {ky}")
    ten, pool, loi_van, tinh_toan = CURRICULUM[key]
    rng = random.Random(seed)
    part1 = _sample(pool, n_ngan, rng)
    part2 = [loi_van(rng), tinh_toan(rng)]
    title = f"PHIẾU ÔN TẬP TOÁN {lop} — {KY_TEN[ky]}"
    return {"title": title, "part1": part1, "part2": part2, "ten_ky": ten}


def danh_muc_ky():
    out = []
    for lop in (3, 4, 5):
        for ky in KY_ORDER:
            ten = CURRICULUM[(lop, ky)][0]
            out.append({"lop": lop, "ky": ky, "ten": ten, "nhan": f"Lớp {lop} · {ten}"})
    return out
