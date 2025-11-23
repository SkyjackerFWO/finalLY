@echo off
REM Script tự động setup và chạy Luxury Furniture Website
REM Dành cho Windows

echo.
echo ============================================
echo   LUXURY FURNITURE WEBSITE - AUTO SETUP
echo ============================================
echo.

REM Kiểm tra Python
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python chua duoc cai dat!
    echo Vui long cai dat Python tu: https://www.python.org/downloads/
    pause
    exit /b 1
)

echo [OK] Da tim thay Python
echo.

REM Tạo virtual environment
echo [STEP 1] Tao virtual environment...
python -m venv venv

REM Kích hoạt virtual environment
echo [STEP 2] Kich hoat virtual environment...
call venv\Scripts\activate.bat

REM Cài đặt dependencies
echo [STEP 3] Cai dat cac package can thiet...
python -m pip install --upgrade pip
pip install -r requirements.txt

echo.
echo ============================================
echo   SETUP HOAN TAT!
echo ============================================
echo.
echo Khoi dong server...
echo Website se chay tai: http://localhost:5000
echo Nhan Ctrl+C de dung server
echo.

REM Chạy Flask app
python app.py
