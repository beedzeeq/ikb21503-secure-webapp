# IKB21503 Secure Microservice-Based Web Application (Django)

## Team
- Leader: Abid Haziq
- Members: Luqman Al Hakim, Wan Hafiy, Luqman Nasrul

## What this project includes (per brief)
- User Registration + Login Authentication
- RBAC (Admin vs Normal user)
- Secure CRUD module: Task Management (anti-IDOR ownership checks)
- User profile page
- Admin-only audit log page (login attempts + important activities)

## Quick start (Windows + VS Code) — SQLite (recommended)

> `manage.py` is inside the **src** folder.

### 1) Create + activate venv
```powershell
cd "D:\Uni Stuff\ikb21503-secure-webapp"
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip setuptools wheel
```

### 2) Install dependencies (SQLite)
```powershell
pip install -r requirements.txt
```

### 3) Create .env
```powershell
Copy-Item .env.example .env
```

### 4) Run
```powershell
cd src
python manage.py migrate
python manage.py init_roles
python manage.py runserver
```
Open: http://127.0.0.1:8000

### Default accounts created by `init_roles`
- Admin: `admin` / `AdminPass!234567` (change immediately)
- User: `user1` / `UserPass!234567` (change immediately)

## Optional: Run with Docker Compose (web + Postgres)
This is the simplest way to demonstrate a service-separated deployment (web + db).

1) Create `.env` from the example and set:
- `DJANGO_SECRET_KEY=...`
- `DJANGO_DEBUG=1` (demo)
- `DB_ENGINE=postgres`

2) Start:
```bash
docker compose up --build
```
Open http://localhost:8000

## Security features summary (OWASP/ASVS aligned)
- Server-side input validation (Django forms + model constraints)
- Injection resistance (Django ORM, no raw SQL)
- CSRF protection on all forms
- Session hardening (timeout + secure cookie flags in prod mode)
- RBAC + object-level authorization (anti-IDOR)
- Custom error pages (no stack traces when DEBUG=0)
- Password hashing using Argon2
- Audit logging (login success/failure + CRUD actions)
- Secure headers including a basic CSP

## Security testing (evidence)
```bash
pip install -r requirements-dev.txt
bandit -r src -x src/**/migrations
pip-audit -r requirements.txt
```

## Notes on “microservice-based”
This implementation is intentionally minimal and microservice-inspired:
- Web app is isolated as a service (Docker optional)
- Data store can be swapped to Postgres (Docker Compose) without code changes

## License
For academic use.
