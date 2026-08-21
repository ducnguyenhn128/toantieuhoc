@echo off
REM ==========================================================================
REM  KHOI DONG UNG DUNG TAO PHIEU BAI TAP TOAN TIEU HOC  -  WINDOWS (.bat)
REM --------------------------------------------------------------------------
REM  Luu y: Co 3 file khoi dong cho 3 he dieu hanh, logic phai GIONG NHAU:
REM    - Windows : Chay_app.bat      (file nay)
REM    - macOS   : Chay_app.command  (bam dup tu Finder)
REM    - Linux   : Chay_app.sh       (Ubuntu, chay trong Terminal)
REM  => Khi sua file nay, PHAI SUA CA 3 FILE de dong bo.
REM ==========================================================================
chcp 65001 >nul
title Tao phieu bai tap - Talent Math
cd /d "%~dp0"

echo ============================================
echo   TAO PHIEU BAI TAP TOAN TIEU HOC
echo ============================================
echo.

REM --- Tim Python ---
set "PY="
where py >nul 2>nul && set "PY=py"
if not defined PY where python >nul 2>nul && set "PY=python"
if not defined PY (
  echo [LOI] Chua cai Python. Hay cai Python 3 tai https://www.python.org/downloads/
  echo       Khi cai nho tich chon "Add Python to PATH".
  pause
  exit /b 1
)

echo Dang kiem tra thu vien can thiet...
%PY% -c "import flask, docx" 1>nul 2>nul
if errorlevel 1 (
  echo Dang cai dat Flask va python-docx ^(chi lan dau^)...
  %PY% -m pip install --quiet flask python-docx
)

echo.
echo Dang khoi dong... Trinh duyet se tu mo trang http://127.0.0.1:5000
echo (De TAT app: dong cua so nay hoac bam Ctrl+C)
echo.
%PY% app.py

pause
