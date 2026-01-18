# OWASP/ASVS Control Mapping (Template)

| Control area (ASVS/OWASP) | What we implemented | Where in code | Evidence to capture |
|---|---|---|---|
| Input validation (ASVS V5 / A1) | Django Forms validators + ORM only | `accounts/forms.py`, `tasks/forms.py`, ORM usage in `tasks/views.py` | Screenshots of validation errors + code snippet |
| Authentication & session security (ASVS V2 / A2) | Strong passwords, CSRF, session timeout, secure cookies in prod | `config/settings.py`, login/register pages | Screenshot of CSRF token present, settings snippet |
| Access control (ASVS V4 / A5) | RBAC groups + admin-only audit logs; anti-IDOR by owner filtering | `accounts/management/commands/init_roles.py`, `core/utils.py`, `tasks/views.py`, `audit/views.py` | Show user cannot access others' tasks (404) |
| Error handling (ASVS V7) | Custom 400/403/404/500 templates; DEBUG off in prod | `config/urls.py`, `templates/errors/*` | Screenshot custom 404 page |
| Sensitive data protection (ASVS V3 / A6) | Argon2 password hashing; secrets in `.env`; no secrets in logs | `config/settings.py`, `.env.example` | Screenshot of `.env.example` + settings |
| Logging & monitoring (ASVS V7) | DB-backed audit log of logins + key actions; admin-only view | `audit/models.py`, `audit/signals.py`, `audit/views.py` | Screenshot audit log page |
| Dependency management | `pip-audit` + version pinned requirements | `requirements.txt`, `requirements-dev.txt` | Screenshot/terminal output |
| Output encoding / XSS | Django template auto-escaping, no `safe` usage | templates | Screenshot of rendered output |
