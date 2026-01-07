# Personal AI Employee - System Runner (PowerShell)
# Usage: .\run_system.ps1

Write-Host "Starting Personal AI Employee System..." -ForegroundColor Green

# Check if Python is available
try {
    $python_version = python --version 2>&1
    Write-Host "Python detected: $python_version" -ForegroundColor Cyan
} catch {
    Write-Host "Python is not installed or not in PATH" -ForegroundColor Red
    Write-Host "Please install Python 3.13+ and add it to your PATH" -ForegroundColor Red
    Read-Host "Press Enter to exit"
    exit 1
}

# Check if required packages are installed
try {
    python -c "import watchdog" 2>$null
    if ($LASTEXITCODE -ne 0) {
        Write-Host "Installing required packages..." -ForegroundColor Yellow
        python -m pip install watchdog schedule
    }
} catch {
    Write-Host "Error checking/installing packages: $_" -ForegroundColor Red
}

# Check if .env file exists, if not copy from .env.example
if (-not (Test-Path ".env")) {
    Write-Host "Creating .env file from example..." -ForegroundColor Yellow
    if (Test-Path ".env.example") {
        Copy-Item ".env.example" ".env"
        Write-Host "Please edit .env with your actual configuration values" -ForegroundColor Yellow
    } else {
        Write-Host "Warning: .env.example not found" -ForegroundColor Red
    }
}

# Create required directories if they don't exist
if (-not (Test-Path "queues")) {
    New-Item -ItemType Directory -Path "queues" -Force
    Write-Host "Created queues directory" -ForegroundColor Cyan
}

if (-not (Test-Path "logs")) {
    New-Item -ItemType Directory -Path "logs" -Force
    Write-Host "Created logs directory" -ForegroundColor Cyan
}

# Start the main watcher
Write-Host "Starting Personal AI Employee Watcher System..." -ForegroundColor Green
python .\specify\watchers\main_watcher.py

Read-Host "Press Enter to exit"