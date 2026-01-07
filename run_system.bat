@echo off
REM Personal AI Employee - System Runner
REM Usage: run_system.bat

echo Starting Personal AI Employee System...

REM Check if Python is available
python --version >nul 2>&1
if errorlevel 1 (
    echo Python is not installed or not in PATH
    echo Please install Python 3.13+ and add it to your PATH
    pause
    exit /b 1
)

REM Check if required packages are installed
python -c "import watchdog" >nul 2>&1
if errorlevel 1 (
    echo Installing required packages...
    pip install watchdog schedule
)

REM Check if .env file exists, if not copy from .env.example
if not exist .env (
    echo Creating .env file from example...
    if exist .env.example (
        copy .env.example .env
        echo Please edit .env with your actual configuration values
    ) else (
        echo Warning: .env.example not found
    )
)

REM Create required directories if they don't exist
if not exist queues mkdir queues
if not exist logs mkdir logs

REM Start the main watcher
echo Starting Personal AI Employee Watcher System...
python .specify\watchers\main_watcher.py

pause