@echo off
echo ========================================
echo Banking Management System - Quick Start
echo ========================================
echo.

echo Step 1: Creating virtual environment...
python -m venv venv
if errorlevel 1 (
    echo ERROR: Failed to create virtual environment
    pause
    exit /b 1
)
echo Virtual environment created successfully!
echo.

echo Step 2: Activating virtual environment...
call venv\Scripts\activate.bat
echo.

echo Step 3: Installing dependencies...
pip install -r requirements.txt
if errorlevel 1 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)
echo Dependencies installed successfully!
echo.

echo Step 4: Setup Instructions
echo ========================================
echo IMPORTANT: Before running the application:
echo.
echo 1. Make sure MySQL server is running
echo 2. Run the database.sql script:
echo    mysql -u root -p ^< database.sql
echo.
echo 3. Update database credentials in app/config.py:
echo    - DB_USER
echo    - DB_PASSWORD
echo.
echo 4. Generate admin password hash:
echo    python -c "from werkzeug.security import generate_password_hash; print(generate_password_hash('admin123'))"
echo.
echo ========================================
echo.

echo Ready to start? (Make sure you completed steps 1-4 above)
pause

echo.
echo Starting Flask application...
python run.py

pause
