# -*- coding: utf-8 -*-
"""
Launcher da nen tang (Windows / macOS / Ubuntu) cho app tao phieu bai tap.
Chay bat ky may nao co Python 3:
    python run.py        (hoac:  python3 run.py)

Luu y: Co 3 file khoi dong bang shell cho 3 he dieu hanh, logic giong nhau:
    - Windows : Chay_app.bat
    - macOS   : Chay_app.command
    - Linux   : Chay_app.sh
File Python nay la ban sao de phong, dung chung cho moi he dieu hanh.
Neu sua logic khoi dong o day, nho cap nhat ca 3 file shell tuong ung.
"""
import os
import sys
import subprocess


def _tim_python():
    """Tim interpreter Python phu hop theo he dieu hanh."""
    # Dung chinh interpreter dang chay file nay neu la python3
    if sys.version_info[0] == 3:
        return sys.executable
    # Tim python3 / python trong PATH
    for cmd in ("python3", "python"):
        try:
            subprocess.run([cmd, "--version"], check=True,
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            return cmd
        except Exception:
            continue
    return None


def main():
    # Vao dung thu muc chua file nay (de tim thay app.py)
    os.chdir(os.path.dirname(os.path.abspath(__file__)))

    print("=" * 44)
    print("  TAO PHIEU BAI TAP TOAN TIEU HOC")
    print("=" * 44)
    print()

    py = _tim_python()
    if not py:
        print("[LOI] Chua cai Python 3.")
        print("      - Windows: https://www.python.org/downloads/ (tich 'Add Python to PATH')")
        print("      - macOS:   https://www.python.org/downloads/  hoac  brew install python")
        print("      - Ubuntu:  sudo apt install -y python3 python3-pip")
        input("Nhan Enter de thoat...")
        sys.exit(1)

    # Kiem tra + cai thu vien can thiet (flask, python-docx)
    print("Dang kiem tra thu vien can thiet...")
    try:
        subprocess.run([py, "-c", "import flask, docx"], check=True,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    except Exception:
        print("Dang cai dat Flask va python-docx (chi lan dau)...")
        subprocess.run([py, "-m", "pip", "install", "flask", "python-docx"])

    print()
    print("Dang khoi dong... Trinh duyet se tu mo trang http://127.0.0.1:5000")
    print("(De TAT app: bam Ctrl+C)")
    print()

    # Chay app.py cung interpreter
    subprocess.run([py, "app.py"])


if __name__ == "__main__":
    main()