# -*- coding: utf-8 -*-
"""
Bo sinh de ngau nhien cho Toan tieu hoc lop 3-4-5.

Moi dang bai la 1 ham gen(n, rng) -> list[str] (danh sach cau hoi).
DANG_BAI: danh muc de app hien thi. Moi muc gom:
  id, ten (hien thi), lop, phan (goi y "1" tra loi ngan / "2" trinh bay), gen.
"""
import random
from fractions import Fraction

# ------------------------------------------------------------------ tien ich

def _r(rng, a, b):
    return rng.randint(a, b)


def _fmt(n):
    """Dinh dang so nguyen co dau cham phan nghin: 12345 -> 12.345"""
    return f"{n:,}".replace(",", ".")


def _fmt_dec(x, nd=2):
    """So thap phan kieu VN (dau phay)."""
    s = f"{x:.{nd}f}".rstrip("0").rstrip(".")
    return s.replace(".", ",")


DVDO = ["kg", "lít", "m", "cái", "quyển", "cây", "gói", "hộp"]
TENVAT = ["gạo", "đường", "dầu", "vải", "kẹo", "sách", "bút", "táo", "cam"]
TENNGUOI = ["An", "Bình", "Chi", "Dũng", "Hoa", "Lan", "Minh", "Nam"]


# ================================================================== LOP 3

def dat_tinh_cong_tru_l3(n, rng):
    out = []
    for _ in range(n):
        a = _r(rng, 100, 999)
        b = _r(rng, 100, 999)
        if rng.random() < 0.5:
            out.append(f"{a} + {b}")
        else:
            if a < b:
                a, b = b, a
            out.append(f"{a} − {b}")
    return out


def nhan_chia_bang_l3(n, rng):
    out = []
    for _ in range(n):
        if rng.random() < 0.5:
            a = _r(rng, 12, 99)
            b = _r(rng, 2, 9)
            out.append(f"{a} × {b}")
        else:
            b = _r(rng, 2, 9)
            q = _r(rng, 11, 99)
            out.append(f"{b * q} : {b}")
    return out


def tim_x_l3(n, rng):
    out = []
    for _ in range(n):
        t = rng.choice(["cong", "tru", "nhan", "chia"])
        if t == "cong":
            b = _r(rng, 100, 400); res = _r(rng, 400, 900)
            out.append(f"x + {b} = {res}")
        elif t == "tru":
            b = _r(rng, 100, 400); res = _r(rng, 100, 400)
            out.append(f"x − {b} = {res}")
        elif t == "nhan":
            b = _r(rng, 2, 9); res = b * _r(rng, 10, 90)
            out.append(f"x × {b} = {res}")
        else:
            b = _r(rng, 2, 9); q = _r(rng, 10, 90)
            out.append(f"x : {b} = {q}")
    return out


def toan_loi_van_l3(n, rng):
    out = []
    for _ in range(n):
        ten = rng.choice(TENNGUOI); vat = rng.choice(TENVAT); dv = rng.choice(DVDO)
        a = _r(rng, 3, 9); b = _r(rng, 12, 40)
        out.append(f"{ten} có {a} {dv} {vat}, mỗi {dv} nặng {b} kg (như nhau). "
                   f"Hỏi {ten} có tất cả bao nhiêu ki-lô-gam {vat}?")
    return out


# ================================================================== LOP 4

def dat_tinh_l4(n, rng):
    out = []
    for _ in range(n):
        t = rng.choice(["nhan", "chia", "cong", "tru"])
        if t == "nhan":
            a = _r(rng, 123, 9999); b = _r(rng, 12, 99)
            out.append(f"{_fmt(a)} × {b}")
        elif t == "chia":
            b = _r(rng, 12, 99); q = _r(rng, 20, 400)
            out.append(f"{_fmt(b * q)} : {b}")
        elif t == "cong":
            a = _r(rng, 1000, 99999); b = _r(rng, 1000, 99999)
            out.append(f"{_fmt(a)} + {_fmt(b)}")
        else:
            a = _r(rng, 10000, 99999); b = _r(rng, 1000, 9999)
            out.append(f"{_fmt(a)} − {_fmt(b)}")
    return out


def tim_hai_so_tong_hieu_l4(n, rng):
    out = []
    for _ in range(n):
        be = _r(rng, 10, 90); hieu = _r(rng, 6, 40)
        lon = be + hieu; tong = be + lon
        out.append(f"Tổng của hai số là {tong}, hiệu của hai số là {hieu}. Tìm hai số đó.")
    return out


def tim_hai_so_tong_ti_l4(n, rng):
    out = []
    for _ in range(n):
        a = _r(rng, 2, 5); b = _r(rng, 2, 5)
        while b == a:
            b = _r(rng, 2, 5)
        k = _r(rng, 4, 12)
        tong = (a + b) * k
        out.append(f"Hai số có tổng bằng {tong}, tỉ số của hai số là {a}/{b}. Tìm hai số đó.")
    return out


def phan_so_l4(n, rng):
    out = []
    for _ in range(n):
        op = rng.choice(["+", "−", "×"])
        d1 = _r(rng, 2, 12); d2 = _r(rng, 2, 12)
        n1 = _r(rng, 1, d1); n2 = _r(rng, 1, d2)
        out.append(f"{n1}/{d1} {op} {n2}/{d2}")
    return out


def toan_loi_van_l4(n, rng):
    out = []
    for _ in range(n):
        vat = rng.choice(TENVAT)
        d1 = _r(rng, 2, 5); d2 = _r(rng, 2, 5)
        m1 = _r(rng, 120, 300); m2 = _r(rng, 120, 300)
        out.append(f"Một cửa hàng trong {d1} ngày đầu mỗi ngày bán được {_fmt(m1)} kg "
                   f"{vat}, trong {d2} ngày sau mỗi ngày bán được {_fmt(m2)} kg. Hỏi "
                   f"trung bình mỗi ngày cửa hàng bán được bao nhiêu ki-lô-gam {vat}?")
    return out


# ================================================================== LOP 5

def cong_tru_thap_phan_l5(n, rng):
    out = []
    for _ in range(n):
        a = round(rng.uniform(1, 999), 2); b = round(rng.uniform(1, 999), 2)
        op = rng.choice(["+", "−"])
        if op == "−" and a < b:
            a, b = b, a
        out.append(f"{_fmt_dec(a)} {op} {_fmt_dec(b)}")
    return out


def nhan_chia_thap_phan_l5(n, rng):
    out = []
    for _ in range(n):
        if rng.random() < 0.5:
            a = round(rng.uniform(1, 99), 2); b = round(rng.uniform(1.1, 9.9), 1)
            out.append(f"{_fmt_dec(a)} × {_fmt_dec(b,1)}")
        else:
            b = round(rng.uniform(1.1, 9.9), 1); q = round(rng.uniform(2, 40), 1)
            a = round(b * q, 2)
            out.append(f"{_fmt_dec(a)} : {_fmt_dec(b,1)}")
    return out


def ti_so_phan_tram_l5(n, rng):
    out = []
    for _ in range(n):
        t = rng.choice(["timpt", "timgiatri", "timtong"])
        if t == "timpt":
            a = _r(rng, 10, 90); b = _r(rng, 100, 400)
            out.append(f"Tìm tỉ số phần trăm của {a} và {b}.")
        elif t == "timgiatri":
            p = rng.choice([10, 12, 15, 20, 25, 30, 40, 50, 75])
            base = _r(rng, 2, 20) * 100
            out.append(f"Tìm {p}% của {_fmt(base)}.")
        else:
            p = rng.choice([20, 25, 40, 50, 75])
            base = _r(rng, 2, 20) * 100
            out.append(f"Biết {p}% của một số là {_fmt(base)}. Tìm số đó.")
    return out


def hinh_hoc_l5(n, rng):
    out = []
    for _ in range(n):
        t = rng.choice(["cn", "tg", "hthang"])
        if t == "cn":
            d = _r(rng, 6, 40); r = _r(rng, 3, d - 1)
            out.append(f"Một hình chữ nhật có chiều dài {d} cm, chiều rộng {r} cm. "
                       f"Tính chu vi và diện tích của hình đó.")
        elif t == "tg":
            a = _r(rng, 6, 30); h = _r(rng, 4, 20)
            out.append(f"Một hình tam giác có độ dài đáy {a} cm và chiều cao {h} cm. "
                       f"Tính diện tích của hình tam giác đó.")
        else:
            a = _r(rng, 8, 24); b = _r(rng, 5, a - 1); h = _r(rng, 4, 16)
            out.append(f"Một hình thang có đáy lớn {a} cm, đáy bé {b} cm, chiều cao "
                       f"{h} cm. Tính diện tích hình thang đó.")
    return out


def toan_loi_van_l5(n, rng):
    out = []
    for _ in range(n):
        ten = rng.choice(TENNGUOI); vat = rng.choice(TENVAT)
        p = rng.choice([10, 15, 20, 25]); base = _r(rng, 2, 20) * 100
        out.append(f"Một cửa hàng có {_fmt(base)} kg {vat}. Ngày thứ nhất bán được "
                   f"{p}% số {vat} đó. Hỏi ngày thứ nhất cửa hàng bán được bao nhiêu "
                   f"ki-lô-gam {vat} và còn lại bao nhiêu ki-lô-gam?")
    return out


# ================================================================== DANH MUC

DANG_BAI = [
    # id, ten, lop, phan goi y, gen
    ("l3_dattinh",   "Đặt tính rồi tính (cộng, trừ trong 1000)", 3, "1", dat_tinh_cong_tru_l3),
    ("l3_nhanchia",  "Nhân, chia trong bảng",                    3, "1", nhan_chia_bang_l3),
    ("l3_timx",      "Tìm x",                                    3, "1", tim_x_l3),
    ("l3_loivan",    "Giải toán có lời văn (lớp 3)",             3, "2", toan_loi_van_l3),

    ("l4_dattinh",   "Đặt tính rồi tính (nhân, chia, cộng, trừ lớn)", 4, "1", dat_tinh_l4),
    ("l4_tonghieu",  "Tìm hai số biết tổng và hiệu",             4, "2", tim_hai_so_tong_hieu_l4),
    ("l4_tongti",    "Tìm hai số biết tổng và tỉ số",            4, "2", tim_hai_so_tong_ti_l4),
    ("l4_phanso",    "Phép tính phân số",                        4, "1", phan_so_l4),
    ("l4_loivan",    "Giải toán có lời văn (lớp 4)",             4, "2", toan_loi_van_l4),

    ("l5_ttphancong", "Cộng, trừ số thập phân",                  5, "1", cong_tru_thap_phan_l5),
    ("l5_ttphannhan", "Nhân, chia số thập phân",                 5, "1", nhan_chia_thap_phan_l5),
    ("l5_phantram",   "Tỉ số phần trăm",                         5, "1", ti_so_phan_tram_l5),
    ("l5_hinhhoc",    "Hình học (chu vi, diện tích)",            5, "2", hinh_hoc_l5),
    ("l5_loivan",     "Giải toán có lời văn (lớp 5)",            5, "2", toan_loi_van_l5),
]

_BY_ID = {d[0]: d for d in DANG_BAI}


def sinh_de(dang_id, n=6, seed=None):
    """Sinh `n` cau tu dang bai `dang_id`. Tra ve list[str]."""
    if dang_id not in _BY_ID:
        raise KeyError(f"Khong co dang bai: {dang_id}")
    rng = random.Random(seed)
    gen = _BY_ID[dang_id][4]
    # sinh du roi loc trung
    seen, out, guard = set(), [], 0
    while len(out) < n and guard < n * 20:
        for q in gen(n, rng):
            if q not in seen:
                seen.add(q); out.append(q)
                if len(out) >= n:
                    break
        guard += 1
    return out[:n]


def danh_muc():
    """Tra ve danh muc cho app (khong kem ham gen)."""
    return [{"id": i, "ten": t, "lop": l, "phan": p} for (i, t, l, p, _) in DANG_BAI]
