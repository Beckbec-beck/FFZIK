@echo off
title FFZik App - Quick Run
color 0A
echo ====================================
echo   FFZik App - Quick Run
echo ====================================
echo.

REM ตรวจสอบว่า Python ติดตั้งแล้วหรือยัง
where python >nul 2>&1
if %errorlevel% neq 0 (
    echo.
    echo [ERROR] ไม่พบ Python ในระบบ!
    echo.
    echo กรุณาติดตั้ง Python ก่อนใช้งาน:
    echo.
    echo 1. ไปที่ https://www.python.org/downloads/
    echo 2. ดาวน์โหลด Python 3.8 หรือใหม่กว่า
    echo 3. ติดตั้ง และ ตรวจสอบว่าติ๊ก "Add Python to PATH"
    echo.
    echo หรือ
    echo.
    echo ใช้ไฟล์ .exe ที่สร้างไว้แล้วจาก folder dist/
    echo (ไม่ต้องติดตั้ง Python)
    echo.
    pause
    exit /b 1
)

echo [OK] พบ Python:
python --version
echo.

REM ตรวจสอบว่าติดตั้ง PyQt5 แล้วหรือยัง
echo กำลังตรวจสอบ PyQt5...
python -c "import PyQt5" 2>nul
if %errorlevel% neq 0 (
    echo PyQt5 ยังไม่ได้ติดตั้ง
    echo กำลังติดตั้ง PyQt5...
    echo.
    python -m pip install PyQt5
    if %errorlevel% neq 0 (
        echo.
        echo [ERROR] ไม่สามารถติดตั้ง PyQt5 ได้
        echo ลองใช้คำสั่งนี้:
        echo   python -m pip install --user PyQt5
        echo.
        pause
        exit /b 1
    )
    echo [OK] ติดตั้ง PyQt5 สำเร็จ
) else (
    echo [OK] PyQt5 ติดตั้งแล้ว
)

echo.
echo กำลังเปิดแอปพลิเคชัน...
echo.
python ffzik_app.py

if %errorlevel% neq 0 (
    echo.
    echo [ERROR] เกิดข้อผิดพลาดในการรันแอป
    echo.
    pause
)
