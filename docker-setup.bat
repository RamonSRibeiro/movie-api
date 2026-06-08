@echo off
REM Docker setup script for Windows

echo.
echo 🐳 Movies API - Docker Setup
echo ============================
echo.

REM Check if Docker is installed
docker --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Docker is not installed
    echo Please install Docker from: https://docs.docker.com/get-docker/
    exit /b 1
)

REM Check if Docker Compose is installed
docker-compose --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Docker Compose is not installed
    echo Please install Docker Compose from: https://docs.docker.com/compose/install/
    exit /b 1
)

echo ✅ Docker found:
docker --version
echo ✅ Docker Compose found:
docker-compose --version
echo.

REM Create .env file if it doesn't exist
if not exist .env (
    echo 📝 Creating .env file...
    copy .env.example .env
    echo ⚠️ Please edit .env with your desired configuration
)

REM Build and start containers
echo 🔨 Building Docker images...
docker-compose build

echo ▶️ Starting containers...
docker-compose up -d

REM Wait for database to be ready
echo ⏳ Waiting for database to be ready...
timeout /t 10

REM Run migrations
echo 🗄️ Running migrations...
docker-compose exec -T api python manage.py migrate

REM Create superuser
set /p CREATE_SUPER="Do you want to create a superuser? (y/n): "
if /i "%CREATE_SUPER%"=="y" (
    docker-compose exec api python manage.py createsuperuser
)

REM Load sample data
set /p LOAD_DATA="Do you want to load sample data? (y/n): "
if /i "%LOAD_DATA%"=="y" (
    docker-compose exec api python manage.py shell ^< load_sample_data.py
)

echo.
echo ✅ Setup completed!
echo.
echo Services running:
echo   - API: http://localhost:8000/api/
echo   - Admin: http://localhost:8000/admin/
echo   - Database: localhost:5432
echo.
echo Useful commands:
echo   - View logs: docker-compose logs -f
echo   - Stop containers: docker-compose down
echo   - Restart containers: docker-compose restart
echo   - Access shell: docker-compose exec api python manage.py shell
echo.
pause
