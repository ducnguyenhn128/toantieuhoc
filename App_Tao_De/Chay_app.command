#!/usr/bin/env bash
# ==========================================================================
#  KHOI DONG UNG DUNG TAO PHIEU BAI TAP TOAN TIEU HOC  -  macOS (.command)
# --------------------------------------------------------------------------
#  File nay danh cho macOS: bam dup trong Finder de chay (mo Terminal tu dong).
#  Luu y: Co 3 file khoi dong cho 3 he dieu hanh, logic phai GIONG NHAU:
#    - Windows : Chay_app.bat      (bam dup)
#    - macOS   : Chay_app.command  (file nay - bam dup tu Finder)
#    - Linux   : Chay_app.sh       (Ubuntu, chay trong Terminal)
#  => Khi sua file nay, PHAI SUA CA 3 FILE de dong bo.
# ==========================================================================

# Vao dung thu muc chua script nay (de tim thay app.py)
cd "$(dirname "$0")" || exit 1

echo "============================================"
echo "  TAO PHIEU BAI TAP TOAN TIEU HOC"
echo "============================================"
echo ""

# --- Tim Python 3 ---
PY=""
if command -v python3 >/dev/null 2>&1; then
  PY="python3"
elif command -v python >/dev/null 2>&1; then
  PY="python"
fi

if [ -z "$PY" ]; then
  echo "[LOI] Chua cai Python 3."
  echo "      - macOS: cai tu https://www.python.org/downloads/  hoac:  brew install python"
  echo ""
  read -p "Nhan Enter de thoat..."
  exit 1
fi

# --- Kiem tra + cai thu vien can thiet (flask, python-docx) ---
echo "Dang kiem tra thu vien can thiet..."
if ! "$PY" -c "import flask, docx" >/dev/null 2>&1; then
  echo "Dang cai dat Flask va python-docx (chi lan dau)..."
  # Thu cai vao user (khong can sudo); neu loi thi cai binh thuong
  "$PY" -m pip install --user flask python-docx || "$PY" -m pip install flask python-docx
fi

echo ""
echo "Dang khoi dong... Trinh duyet se tu mo trang http://127.0.0.1:5000"
echo "(De TAT app: bam Ctrl+C trong cua so Terminal nay hoac dong cua so Terminal)"
echo ""

"$PY" app.py

echo ""
read -p "Da dung app. Nhan Enter de dong cua so..."