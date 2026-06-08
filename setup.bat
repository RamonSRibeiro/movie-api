@echo off
REM Windows setup script for Movies API

echo.
echo 🎬 Movies API Setup Script
echo ==========================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed. Please install Python 3.11+
    exit /b 1
)

echo ✅ Python found: 
python --version

REM Create virtual environment
echo.
echo 📦 Creating virtual environment...
python -m venv venv

REM Activate virtual environment
echo ⚙️ Activating virtual environment...
call venv\Scripts\activate.bat

REM Install dependencies
echo 📥 Installing dependencies...
pip install -r requirements.txt

REM Create .env file if it doesn't exist
if not exist .env (
    echo 📝 Creating .env file...
    copy .env.local .env
    echo ⚠️ Please edit .env with your database credentials
)

REM Run migrations
echo 🗄️ Running migrations...
python manage.py migrate

REM Create superuser (optional)
set /p CREATE_SUPER="Do you want to create a superuser now? (y/n): "
if /i "%CREATE_SUPER%"=="y" (
    python manage.py createsuperuser
)

REM Load sample data (optional)
set /p LOAD_DATA="Do you want to load sample data? (y/n): "
if /i "%LOAD_DATA%"=="y" (
    python manage.py shell < load_sample_data.py
)

echo.
echo ✅ Setup completed!
echo.
echo To start the development server:
echo   1. Activate virtual environment: venv\Scripts\activate.bat
echo   2. Run: python manage.py runserver
echo.
echo API will be available at: http://localhost:8000/api/
echo Admin panel at: http://localhost:8000/admin/
echo.
pause
