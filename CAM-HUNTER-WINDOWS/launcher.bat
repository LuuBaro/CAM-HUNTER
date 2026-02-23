@echo off
title CAM-HUNTER WINDOWS - FINAL FIX
color 0A
echo ==========================================
echo       SYSTEM INITIALIZING...
echo ==========================================

:: Xác định lệnh Python
set PY_CMD=py
py --version >nul 2>&1
if %errorlevel% neq 0 (
    set PY_CMD=python
)

echo [+] Using Python command: %PY_CMD%

:: Sửa lỗi PIP và cài đặt từ file requirements.txt
echo [+] Checking/Repairing PIP...
%PY_CMD% -m ensurepip --default-pip >nul 2>&1

echo [+] Installing ALL required libraries (Please wait)...
%PY_CMD% -m pip install -r requirements.txt --quiet

echo [+] Starting CAM-HUNTER...
echo ------------------------------------------
%PY_CMD% main.py
if %errorlevel% neq 0 (
    echo.
    echo [!] Program exited with error. 
    echo [!] Manual install fallback...
    %PY_CMD% -m pip install requests rich pyfiglet colorama googlesearch-python
    %PY_CMD% main.py
)
pause