# Run the app (Windows PowerShell)
Set-Location -Path $PSScriptRoot

if (-not (Test-Path .\.venv)) {
  Write-Host "No venv found. Run .\setup_windows.ps1 first." -ForegroundColor Red
  exit 1
}

.\.venv\Scripts\Activate.ps1

Set-Location -Path "src"
python manage.py migrate
python manage.py init_roles
python manage.py runserver
