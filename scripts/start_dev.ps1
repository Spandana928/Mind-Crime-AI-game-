# MindCrime AI — Local Development Launcher (Windows PowerShell)
$Root = Split-Path -Parent $PSScriptRoot
Write-Host "Starting MindCrime AI Backend on http://127.0.0.1:8000 ..." -ForegroundColor Cyan
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd '$Root\backend'; if (Test-Path .venv\Scripts\Activate.ps1) { .\.venv\Scripts\Activate.ps1 }; alembic upgrade head; uvicorn app.main:app --reload --port 8000"
Write-Host "Starting MindCrime AI Frontend on http://localhost:4200 ..." -ForegroundColor Gold
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd '$Root\frontend'; npm.cmd start"
