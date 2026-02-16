@echo off
title FFZik - EXE Builder
color 0B
cls

echo ============================================================
echo        FFZik Application - EXE Builder
echo ============================================================
echo.
echo สคริปต์นี้จะสร้างไฟล์ FFZik.exe ให้คุณอัตโนมัติ
echo.
echo ============================================================
echo.

REM ตรวจสอบว่ามี Python หรือไม่
where python >nul 2>&1
if %errorlevel% neq 0 (
    echo [X] ไม่พบ Python ในระบบ!
    echo.
    echo กรุณาติดตั้ง Python ก่อน:
    echo 1. ไปที่ https://www.python.org/downloads/
    echo 2. ดาวน์โหลดและติดตั้ง
    echo 3. ติ๊กช่อง "Add Python to PATH"
    echo 4. กลับมารันไฟล์นี้อีกครั้ง
    echo.
    pause
    exit /b 1
)

echo [OK] พบ Python:
python --version
echo.

REM ตรวจสอบว่ามีไฟล์ต้นฉบับหรือไม่
if not exist "ffzik_app.py" (
    echo [ERROR] ไม่พบไฟล์ ffzik_app.py
    echo กรุณาตรวจสอบว่าอยู่ใน folder เดียวกัน
    echo.
    pause
    exit /b 1
)

echo [OK] พบไฟล์ ffzik_app.py
echo.

echo ============================================================
echo   ขั้นตอนที่ 1: ติดตั้ง Libraries
echo ============================================================
echo.

echo กำลังติดตั้ง PyQt5...
python -m pip install PyQt5 --quiet --disable-pip-version-check
if %errorlevel% neq 0 (
    echo [!] ติดตั้ง PyQt5 ไม่สำเร็จ ลองอีกครั้ง...
    python -m pip install --user PyQt5
)
echo [OK] PyQt5 พร้อมใช้งาน
echo.

echo กำลังติดตั้ง PyInstaller...
python -m pip install pyinstaller --quiet --disable-pip-version-check
if %errorlevel% neq 0 (
    echo [!] ติดตั้ง PyInstaller ไม่สำเร็จ ลองอีกครั้ง...
    python -m pip install --user pyinstaller
)
echo [OK] PyInstaller พร้อมใช้งาน
echo.

echo ============================================================
echo   ขั้นตอนที่ 2: สร้างไฟล์ .exe
echo ============================================================
echo.
echo กำลังสร้าง FFZik.exe ...
echo กรุณารอสักครู่ (ประมาณ 3-5 นาที)
echo.
echo [หากต้องการยกเลิก กด Ctrl+C]
echo.

REM ลบ folder เก่า (ถ้ามี)
if exist "build" rmdir /s /q build
if exist "dist" rmdir /s /q dist
if exist "FFZik.spec" del /q FFZik.spec

REM สร้าง .exe
pyinstaller --onefile --windowed --name="FFZik" ffzik_app.py

if %errorlevel% neq 0 (
    echo.
    echo ============================================================
    echo   [ERROR] สร้างไฟล์ .exe ไม่สำเร็จ!
    echo ============================================================
    echo.
    echo ลองแก้ไขโดย:
    echo 1. รันใหม่อีกครั้ง
    echo 2. ปิด Antivirus ชั่วคราว
    echo 3. รัน Command Prompt as Administrator
    echo.
    pause
    exit /b 1
)

echo.
echo ============================================================
echo   สำเร็จ!
echo ============================================================
echo.
echo ไฟล์ .exe ถูกสร้างแล้ว!
echo.
echo ตำแหน่ง: dist\FFZik.exe
echo ขนาด:
dir dist\FFZik.exe | find "FFZik.exe"
echo.
echo คุณสามารถนำไฟล์ FFZik.exe ไปใช้ที่ไหนก็ได้
echo ไม่ต้องติดตั้ง Python หรือ Library อื่นๆ
echo.

REM ถามว่าต้องการทดสอบหรือไม่
echo ============================================================
choice /C YN /M "ต้องการทดสอบรันแอปตอนนี้หรือไม่"
if %errorlevel% equ 1 (
    echo.
    echo กำลังเปิด FFZik.exe...
    start dist\FFZik.exe
    echo.
    echo หากแอปเปิดขึ้นมาแสดงว่าสำเร็จ!
)

echo.
echo ============================================================
echo   เคล็ดลับ
echo ============================================================
echo.
echo - สามารถคัดลอก FFZik.exe ไปใช้เครื่องอื่นได้เลย
echo - ไฟล์อาจถูก Antivirus เตือน (False Positive)
echo - ถ้าต้องการเพิ่มไอคอน: ใช้คำสั่ง
echo   pyinstaller --onefile --windowed --icon=icon.ico --name="FFZik" ffzik_app.py
echo.
pause
