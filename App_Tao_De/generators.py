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


# ------------------------------------------------------------------ lop 4 bo sung (KNTT)

def lam_tron_so_l4(n, rng):
    """Lam tron so den hang nghin / chuc nghin / tram nghin."""
    out = []
    for _ in range(n):
        ten, don = rng.choice([("nghìn", 1000), ("chục nghìn", 10000),
                               ("trăm nghìn", 100000)])
        so = _r(rng, don * 2, 999999)
        out.append(f"Làm tròn số {_fmt(so)} đến hàng {ten}.")
    return out


def so_sanh_so_l4(n, rng):
    """So sanh hai so hoac sap xep day so co nhieu chu so."""
    out = []
    for _ in range(n):
        if rng.random() < 0.5:
            a = _r(rng, 10000, 999999); b = _r(rng, 10000, 999999)
            out.append(f"Điền dấu thích hợp (>, <, =): {_fmt(a)} … {_fmt(b)}")
        else:
            xs = rng.sample(range(10000, 999999), 4)
            out.append("Sắp xếp các số sau theo thứ tự từ bé đến lớn: "
                       + "; ".join(_fmt(x) for x in xs) + ".")
    return out


def bieu_thuc_chu_l4(n, rng):
    """Tinh gia tri bieu thuc chua chu."""
    out = []
    for _ in range(n):
        k = rng.choice([1, 2, 3])
        if k == 1:
            b = _r(rng, 2, 9); c = _r(rng, 10, 90); a = _r(rng, 10, 50)
            out.append(f"Tính giá trị của biểu thức a × {b} + {c} với a = {a}.")
        elif k == 2:
            a = _r(rng, 100, 500); b = _r(rng, 10, 90); m = _r(rng, 2, 5)
            out.append(f"Tính giá trị của biểu thức a + b × {m} với a = {a} và b = {b}.")
        else:
            aa = _r(rng, 2, 9); bb = _r(rng, 2, 9); m = _r(rng, 10, 40)
            out.append(f"Tính giá trị của biểu thức (m + {aa}) × {bb} với m = {m}.")
    return out


def doi_don_vi_l4(n, rng):
    """Doi don vi do: khoi luong, dien tich, thoi gian."""
    out = []
    for _ in range(n):
        t = rng.choice(["kl", "dt", "tg"])
        if t == "kl":
            lon, be = rng.choice([("tấn", "tạ"), ("tạ", "yến"), ("tấn", "kg"),
                                  ("yến", "kg"), ("tạ", "kg")])
        elif t == "dt":
            lon, be = rng.choice([("m²", "dm²"), ("dm²", "cm²"), ("m²", "cm²")])
        else:
            lon, be = rng.choice([("thế kỉ", "năm"), ("phút", "giây"), ("giờ", "phút")])
        v = _r(rng, 2, 9)
        out.append(f"Viết số thích hợp vào chỗ chấm: {v} {lon} = … {be}.")
    return out


def rut_gon_quy_dong_l4(n, rng):
    """Rut gon phan so hoac quy dong mau so."""
    out = []
    for _ in range(n):
        if rng.random() < 0.5:
            bn = _r(rng, 1, 6); bd = _r(rng, bn + 1, 9); k = _r(rng, 2, 6)
            out.append(f"Rút gọn phân số {bn * k}/{bd * k}.")
        else:
            d1 = _r(rng, 2, 6); d2 = _r(rng, 2, 6)
            while d2 == d1:
                d2 = _r(rng, 2, 6)
            n1 = _r(rng, 1, d1 - 1); n2 = _r(rng, 1, d2 - 1)
            out.append(f"Quy đồng mẫu số hai phân số {n1}/{d1} và {n2}/{d2}.")
    return out


def nhan_chia_phan_so_l4(n, rng):
    """Nhan, chia hai phan so."""
    out = []
    for _ in range(n):
        op = rng.choice(["×", ":"])
        d1 = _r(rng, 2, 9); n1 = _r(rng, 1, d1 - 1)
        d2 = _r(rng, 2, 9); n2 = _r(rng, 1, d2 - 1)
        out.append(f"{n1}/{d1} {op} {n2}/{d2}")
    return out


def trung_binh_cong_l4(n, rng):
    """Tim trung binh cong cua mot day so."""
    out = []
    for _ in range(n):
        k = rng.choice([3, 4])
        nums = [_r(rng, 10, 200) for _ in range(k)]
        out.append("Tìm trung bình cộng của các số: "
                   + "; ".join(str(x) for x in nums) + ".")
    return out


def rut_ve_don_vi_l4(n, rng):
    """Bai toan lien quan den rut ve don vi."""
    out = []
    for _ in range(n):
        vat = rng.choice(TENVAT); dv = rng.choice(["hộp", "túi", "thùng", "bao", "xe"])
        sl = _r(rng, 3, 8); tong = sl * _r(rng, 4, 20); hoi = _r(rng, 2, 9)
        out.append(f"Có {sl} {dv} {vat} như nhau đựng tất cả {tong} kg {vat}. "
                   f"Hỏi {hoi} {dv} như thế đựng bao nhiêu ki-lô-gam {vat}?")
    return out


def dien_tich_binh_hanh_thoi_l4(n, rng):
    """Dien tich hinh binh hanh va hinh thoi."""
    out = []
    for _ in range(n):
        if rng.random() < 0.5:
            a = _r(rng, 6, 30); h = _r(rng, 4, 20)
            out.append(f"Một hình bình hành có độ dài đáy {a} cm và chiều cao {h} cm. "
                       f"Tính diện tích của hình bình hành đó.")
        else:
            d1 = _r(rng, 4, 20) * 2; d2 = _r(rng, 4, 16) * 2
            out.append(f"Một hình thoi có độ dài hai đường chéo là {d1} cm và {d2} cm. "
                       f"Tính diện tích của hình thoi đó.")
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


def hon_so_l5(n, rng):
    """Hon so lop 5: doi hon so <-> phan so, va cong/tru hai hon so cung mau.
    Viet dang 'N a/b' -> worksheet render N kem phan so xep tang (hon so)."""
    out = []
    for _ in range(n):
        t = rng.choice(["doi_ps", "doi_hs", "tinh"])
        if t == "doi_ps":
            # Chuyen hon so thanh phan so
            nguyen = _r(rng, 1, 6)
            d = _r(rng, 2, 9)
            tu = _r(rng, 1, d - 1)
            out.append(f"Viết hỗn số {nguyen} {tu}/{d} dưới dạng phân số.")
        elif t == "doi_hs":
            # Chuyen phan so lon hon 1 thanh hon so
            d = _r(rng, 2, 9)
            nguyen = _r(rng, 1, 6)
            tu = nguyen * d + _r(rng, 1, d - 1)   # tu so > mau so
            out.append(f"Viết phân số {tu}/{d} dưới dạng hỗn số.")
        else:
            # Cong hoac tru hai hon so cung mau
            d = _r(rng, 2, 9)
            n1 = _r(rng, 1, 5); t1 = _r(rng, 1, d - 1)
            n2 = _r(rng, 1, 5); t2 = _r(rng, 1, d - 1)
            op = rng.choice(["+", "−"])
            if op == "−" and (n1, t1) < (n2, t2):
                n1, t1, n2, t2 = n2, t2, n1, t1   # bao dam ket qua khong am
            out.append(f"{n1} {t1}/{d} {op} {n2} {t2}/{d}")
    return out


def so_sanh_lam_tron_tp_l5(n, rng):
    """So sanh hai so thap phan hoac lam tron so thap phan."""
    out = []
    for _ in range(n):
        if rng.random() < 0.5:
            a = round(rng.uniform(1, 99), 2); b = round(rng.uniform(1, 99), 2)
            out.append(f"Điền dấu thích hợp (>, <, =): {_fmt_dec(a)} … {_fmt_dec(b)}")
        else:
            x = round(rng.uniform(1, 99), 2)
            hang = rng.choice(["đơn vị", "phần mười"])
            out.append(f"Làm tròn số {_fmt_dec(x)} đến hàng {hang}.")
    return out


def doi_don_vi_tp_l5(n, rng):
    """Viet so do dai luong duoi dang so thap phan."""
    out = []
    for _ in range(n):
        t = rng.choice(["dodai", "khoiluong", "dientich"])
        if t == "dodai":
            m = _r(rng, 1, 9); cm = _r(rng, 1, 99)
            out.append(f"Viết số đo sau dưới dạng số đo có đơn vị là mét: "
                       f"{m} m {cm} cm = … m.")
        elif t == "khoiluong":
            kg = _r(rng, 1, 9); g = _r(rng, 1, 999)
            out.append(f"Viết số đo sau dưới dạng số đo có đơn vị là ki-lô-gam: "
                       f"{kg} kg {g} g = … kg.")
        else:
            ha = _r(rng, 1, 9); m2 = _r(rng, 100, 9000)
            out.append(f"Viết số thích hợp vào chỗ chấm: {ha} ha {m2} m² = … ha.")
    return out


def nhan_chia_10_l5(n, rng):
    """Nhan, chia so thap phan voi 10; 100; 1000 hoac 0,1; 0,01; 0,001."""
    out = []
    for _ in range(n):
        x = round(rng.uniform(1, 999), 2)
        mul = rng.choice(["10", "100", "1000", "0,1", "0,01", "0,001"])
        op = rng.choice(["×", ":"])
        out.append(f"{_fmt_dec(x)} {op} {mul}")
    return out


def hinh_tron_l5(n, rng):
    """Chu vi va dien tich hinh tron."""
    out = []
    for _ in range(n):
        if rng.random() < 0.5:
            r = _r(rng, 2, 20)
            out.append(f"Một hình tròn có bán kính {r} cm. "
                       f"Tính chu vi và diện tích của hình tròn đó.")
        else:
            d = _r(rng, 4, 40)
            out.append(f"Một hình tròn có đường kính {d} cm. "
                       f"Tính chu vi và diện tích của hình tròn đó.")
    return out


def the_tich_hop_l5(n, rng):
    """The tich, dien tich xung quanh / toan phan hinh hop CN va lap phuong."""
    out = []
    for _ in range(n):
        t = rng.choice(["hcn_v", "lp_v", "hcn_sxq"])
        if t == "hcn_v":
            a = _r(rng, 4, 20); b = _r(rng, 3, 15); c = _r(rng, 2, 12)
            out.append(f"Một hình hộp chữ nhật có chiều dài {a} cm, chiều rộng {b} cm, "
                       f"chiều cao {c} cm. Tính thể tích của hình hộp chữ nhật đó.")
        elif t == "lp_v":
            a = _r(rng, 3, 15)
            out.append(f"Một hình lập phương có cạnh {a} cm. Tính thể tích và diện tích "
                       f"toàn phần của hình lập phương đó.")
        else:
            a = _r(rng, 5, 25); b = _r(rng, 4, 18); c = _r(rng, 3, 15)
            out.append(f"Một hình hộp chữ nhật có chiều dài {a} cm, chiều rộng {b} cm, "
                       f"chiều cao {c} cm. Tính diện tích xung quanh và diện tích toàn "
                       f"phần của hình hộp chữ nhật đó.")
    return out


def so_do_thoi_gian_l5(n, rng):
    """Cong, tru, nhan, chia so do thoi gian."""
    out = []
    for _ in range(n):
        t = rng.choice(["cong", "tru", "nhan", "chia"])
        if t == "cong":
            h1 = _r(rng, 1, 6); m1 = _r(rng, 1, 59); h2 = _r(rng, 1, 5); m2 = _r(rng, 1, 59)
            out.append(f"{h1} giờ {m1} phút + {h2} giờ {m2} phút")
        elif t == "tru":
            h1 = _r(rng, 5, 10); m1 = _r(rng, 10, 59); h2 = _r(rng, 1, 4); m2 = _r(rng, 1, m1)
            out.append(f"{h1} giờ {m1} phút − {h2} giờ {m2} phút")
        elif t == "nhan":
            h = _r(rng, 1, 5); m = _r(rng, 1, 50); k = _r(rng, 2, 5)
            out.append(f"{h} giờ {m} phút × {k}")
        else:
            k = _r(rng, 2, 5); h = _r(rng, 2, 20)
            out.append(f"{h * k} giờ : {k}")
    return out


def chuyen_dong_l5(n, rng):
    """Toan chuyen dong deu: tim van toc / quang duong / thoi gian."""
    out = []
    for _ in range(n):
        pt = rng.choice(["ô tô", "xe máy", "xe đạp"])
        t = rng.choice(["v", "s", "tg"])
        if t == "v":
            s = _r(rng, 60, 240); h = _r(rng, 2, 6)
            out.append(f"Một {pt} đi được quãng đường {s} km trong {h} giờ. "
                       f"Tính vận tốc của {pt} đó.")
        elif t == "s":
            v = _r(rng, 30, 60); h = _r(rng, 2, 5)
            out.append(f"Một {pt} đi với vận tốc {v} km/giờ trong {h} giờ. "
                       f"Tính quãng đường {pt} đó đi được.")
        else:
            v = _r(rng, 30, 60); s = v * _r(rng, 2, 5)
            out.append(f"Một {pt} đi quãng đường {s} km với vận tốc {v} km/giờ. "
                       f"Tính thời gian {pt} đó đi hết quãng đường.")
    return out


def tong_ti_hieu_ti_l5(n, rng):
    """Tim hai so khi biet tong (hoac hieu) va ti so cua hai so."""
    out = []
    for _ in range(n):
        a = _r(rng, 2, 5); b = _r(rng, 2, 5)
        while b == a:
            b = _r(rng, 2, 5)
        k = _r(rng, 4, 15)
        if rng.random() < 0.5:
            tong = (a + b) * k
            out.append(f"Hai số có tổng bằng {tong}, tỉ số của hai số đó là {a}/{b}. "
                       f"Tìm hai số đó.")
        else:
            hieu = abs(a - b) * k
            out.append(f"Hai số có hiệu bằng {hieu}, tỉ số của hai số đó là {a}/{b}. "
                       f"Tìm hai số đó.")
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
    ("l4_phanso",    "Phép tính phân số (cộng, trừ, nhân)",      4, "1", phan_so_l4),
    ("l4_nhanchiaps", "Nhân, chia phân số",                      4, "1", nhan_chia_phan_so_l4),
    ("l4_rutgon",    "Rút gọn, quy đồng phân số",                4, "1", rut_gon_quy_dong_l4),
    ("l4_lamtron",   "Làm tròn số",                              4, "1", lam_tron_so_l4),
    ("l4_sosanh",    "So sánh, sắp xếp số có nhiều chữ số",      4, "1", so_sanh_so_l4),
    ("l4_bieuthuc",  "Tính giá trị biểu thức chứa chữ",          4, "1", bieu_thuc_chu_l4),
    ("l4_doidonvi",  "Đổi đơn vị đo (khối lượng, diện tích, thời gian)", 4, "1", doi_don_vi_l4),
    ("l4_tbc",       "Tìm trung bình cộng",                      4, "1", trung_binh_cong_l4),
    ("l4_rutvedonvi", "Giải toán rút về đơn vị",                 4, "2", rut_ve_don_vi_l4),
    ("l4_dtbhthoi",  "Diện tích hình bình hành, hình thoi",      4, "2", dien_tich_binh_hanh_thoi_l4),
    ("l4_loivan",    "Giải toán có lời văn (lớp 4)",             4, "2", toan_loi_van_l4),

    ("l5_ttphancong", "Cộng, trừ số thập phân",                  5, "1", cong_tru_thap_phan_l5),
    ("l5_ttphannhan", "Nhân, chia số thập phân",                 5, "1", nhan_chia_thap_phan_l5),
    ("l5_phantram",   "Tỉ số phần trăm",                         5, "1", ti_so_phan_tram_l5),
    ("l5_honso",      "Hỗn số (đổi & tính)",                     5, "1", hon_so_l5),
    ("l5_ssltdec",    "So sánh, làm tròn số thập phân",          5, "1", so_sanh_lam_tron_tp_l5),
    ("l5_doidonvitp", "Viết số đo dưới dạng số thập phân",       5, "1", doi_don_vi_tp_l5),
    ("l5_nhanchia10", "Nhân, chia STP với 10; 100; 0,1; 0,01",   5, "1", nhan_chia_10_l5),
    ("l5_thoigian",   "Cộng, trừ, nhân, chia số đo thời gian",   5, "1", so_do_thoi_gian_l5),
    ("l5_hinhhoc",    "Hình học (chu vi, diện tích: CN, tam giác, thang)", 5, "2", hinh_hoc_l5),
    ("l5_hinhtron",   "Chu vi, diện tích hình tròn",             5, "2", hinh_tron_l5),
    ("l5_thetich",    "Thể tích, diện tích hình hộp, lập phương", 5, "2", the_tich_hop_l5),
    ("l5_chuyendong", "Toán chuyển động đều (v, s, t)",          5, "2", chuyen_dong_l5),
    ("l5_tonghieuti", "Tìm hai số biết tổng (hiệu) và tỉ số",    5, "2", tong_ti_hieu_ti_l5),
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
