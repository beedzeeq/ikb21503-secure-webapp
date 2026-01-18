# One-time setup for Windows PowerShell
Set-Location -Path $PSScriptRoot

if (-not (Test-Path .\.venv)) {
  python -m venv .venv
}

.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip setuptools wheel
pip install -r requirements.txt

if (-not (Test-Path .\.env)) {
  Copy-Item .env.example .env
  Write-Host "Created .env from .env.example. Please set DJANGO_SECRET_KEY in .env" -ForegroundColor Yellow
}

Write-Host "Setup complete. Run .\run_windows.ps1" -ForegroundColor Green
