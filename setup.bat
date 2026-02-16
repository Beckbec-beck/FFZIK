@echo off
title FFZik App - Setup & Installation Guide
color 0E
cls

echo ============================================================
echo        FFZik Application - Installation Guide
echo ============================================================
echo.
echo คู่มือการติดตั้งและใช้งาน FFZik App
echo.
echo ============================================================
echo.

REM ตรวจสอบ Python
where python >nul 2>&1
if %errorlevel% neq 0 (
    echo [X] Python: ไม่พบในระบบ
    echo.
    echo ------------------------------------------------------------
    echo   ขั้นตอนที่ 1: ติดตั้ง Python
    echo ------------------------------------------------------------
    echo.
    echo 1. เปิด Browser ไปที่: https://www.python.org/downloads/
    echo 2. คลิก "Download Python 3.12.x" (เวอร์ชันล่าสุด)
    echo 3. เปิดไฟล์ที่ดาวน์โหลดมา
    echo 4. **สำคัญ!** ติ๊กช่อง "Add python.exe to PATH"
    echo 5. คลิก "Install Now"
    echo 6. รอจนติดตั้งเสร็จ
    echo 7. ปิด Command Prompt นี้และเปิดใหม่
    echo 8. รัน setup.bat อีกครั้ง
    echo.
    echo หรือ
    echo.
    echo ------------------------------------------------------------
    echo   ทางเลือก: ใช้ไฟล์ .exe (ไม่ต้องติดตั้ง Python)
    echo ------------------------------------------------------------
    echo.
    echo 1. รันไฟล์ build_ffzik.bat บนคอมที่มี Python
    echo 2. คัดลอกไฟล์ FFZik.exe จาก folder dist/
    echo 3. นำไปใช้บนคอมเครื่องนี้ได้เลย (ไม่ต้องติดตั้งอะไร)
    echo.
    pause
    exit /b 1
)

echo [OK] Python: ติดตั้งแล้ว
python --version
echo.

REM ตรวจสอบ pip
python -m pip --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [X] pip: ไม่พบในระบบ
    echo.
    echo กำลังติดตั้ง pip...
    python -m ensurepip --default-pip
    if %errorlevel% neq 0 (
        echo [ERROR] ไม่สามารถติดตั้ง pip ได้
        echo กรุณาติดตั้ง Python ใหม่
        pause
        exit /b 1
    )
) else (
    echo [OK] pip: ติดตั้งแล้ว
)
echo.

REM ติดตั้ง PyQt5
echo ------------------------------------------------------------
echo   กำลังติดตั้ง PyQt5...
echo ------------------------------------------------------------
echo.
echo กรุณารอสักครู่ (อาจใช้เวลา 1-2 นาที)...
echo.

python -m pip install PyQt5 --quiet
if %errorlevel% neq 0 (
    echo.
    echo [!] ติดตั้งแบบปกติไม่สำเร็จ กำลังลองวิธีอื่น...
    python -m pip install --user PyQt5
    if %errorlevel% neq 0 (
        echo [ERROR] ไม่สามารถติดตั้ง PyQt5 ได้
        echo.
        echo ลองทำตามขั้นตอนนี้:
        echo 1. เปิด Command Prompt as Administrator
        echo 2. รันคำสั่ง: python -m pip install PyQt5
        echo.
        pause
        exit /b 1
    )
)

echo [OK] PyQt5: ติดตั้งสำเร็จ!
echo.

REM ทดสอบว่าทุกอย่างพร้อม
echo ------------------------------------------------------------
echo   ตรวจสอบความพร้อม...
echo ------------------------------------------------------------
echo.

python -c "import sys; import PyQt5; print('Python version:', sys.version); print('PyQt5 version:', PyQt5.QtCore.PYQT_VERSION_STR)" 2>nul
if %errorlevel% neq 0 (
    echo [!] มีปัญหาในการโหลด PyQt5
    pause
    exit /b 1
)

echo.
echo ============================================================
echo   ติดตั้งเสร็จสมบูรณ์!
echo ============================================================
echo.
echo คุณสามารถรันแอปได้แล้วโดย:
echo.
echo 1. ดับเบิลคลิก: run_ffzik_v2.bat
echo 2. หรือพิมพ์: python ffzik_app.py
echo.
echo ============================================================
echo.

choice /C YN /M "ต้องการเปิดแอปเลยตอนนี้หรือไม่"
if %errorlevel% equ 1 (
    echo.
    echo กำลังเปิดแอป...
    python ffzik_app.py
)

echo.
pause
