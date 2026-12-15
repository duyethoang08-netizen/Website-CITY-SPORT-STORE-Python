
@echo off
chcp 65001 > nul

title CITY SPORT STORE

REM Chuyen den thu muc chua file start.bat
cd /d "%~dp0"

echo ==========================================
echo          CITY SPORT STORE
echo ==========================================
echo.

REM Kiem tra Python
where python > nul 2>&1

if errorlevel 1 (
    echo Khong tim thay Python.
    echo Hay cai dat Python truoc khi chay website.
    pause
    exit /b 1
)

REM Tao moi truong ao neu chua co
if not exist "venv\Scripts\python.exe" (
    echo Dang tao moi truong ao...
    python -m venv venv

    if errorlevel 1 (
        echo Khong the tao moi truong ao.
        pause
        exit /b 1
    )
)

REM Cai dat thu vien
echo Dang kiem tra va cai dat thu vien...
venv\Scripts\python.exe -m pip install -r requirements.txt

if errorlevel 1 (
    echo Cai dat thu vien that bai.
    pause
    exit /b 1
)

REM Khoi dong website
echo.
echo ==========================================
echo Website dang khoi dong...
echo Truy cap: http://127.0.0.1:5000
echo ==========================================
echo.

venv\Scripts\python.exe app.py

pause
