@echo off
echo ═══════════════════════════════════════════════════════════
echo  Employee Management System - Complete Startup
echo ═══════════════════════════════════════════════════════════
echo.

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python is not installed or not in PATH
    echo Please install Python 3.8+ from https://www.python.org/
    pause
    exit /b 1
)

echo [✓] Python detected
echo.

REM Start Backend
echo ───────────────────────────────────────────────────────────
echo  Step 1: Starting Backend Server (Port 5000)
echo ───────────────────────────────────────────────────────────
echo.

start "EMS Backend" cmd /k "cd backend && python app.py"
timeout /t 3 >nul

echo [✓] Backend server starting...
echo     URL: http://localhost:5000
echo.

REM Start Frontend  
echo ───────────────────────────────────────────────────────────
echo  Step 2: Starting Frontend Server (Port 8000)
echo ───────────────────────────────────────────────────────────
echo.

start "EMS Frontend" cmd /k "cd frontend && python -m http.server 8000"
timeout /t 3 >nul

echo [✓] Frontend server starting...
echo     URL: http://localhost:8000
echo.

REM Wait for servers to start
echo Waiting for servers to initialize...
timeout /t 5 >nul

echo.
echo ═══════════════════════════════════════════════════════════
echo  ✓ Employee Management System Started Successfully!
echo ═══════════════════════════════════════════════════════════
echo.
echo  Backend API:  http://localhost:5000
echo  Frontend App: http://localhost:8000
echo  Login Page:   http://localhost:8000/login.html
echo.
echo  Default Credentials:
echo  Username: admin
echo  Password: admin123
echo.
echo ───────────────────────────────────────────────────────────
echo  Quick Links:
echo ───────────────────────────────────────────────────────────
echo  • Dashboard:  http://localhost:8000/dashboard.html
echo  • Employees:  http://localhost:8000/index.html
echo  • UI Mockup:  http://localhost:8000/../UI-MOCKUP.html
echo.
echo  Press Ctrl+C in the server windows to stop the servers
echo ═══════════════════════════════════════════════════════════
echo.

REM Open browser to login page
timeout /t 2 >nul
start http://localhost:8000/login.html

pause
