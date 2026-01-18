# Manual Code Review Checklist (Self-Evaluation)

Tick Yes/No and add notes. Categories mirror the brief.

| Area | Check | Yes/No | Notes / Evidence |
|---|---|---|---|
| Input Validation | All forms validate server-side; allowlists/validators used |  |  |
| Input Validation | No raw SQL; ORM/parameterized queries only |  |  |
| Auth & Session | Password policy enforced (min length, common password) |  |  |
| Auth & Session | CSRF enabled on all state-changing forms |  |  |
| Auth & Session | Session timeout configured and tested |  |  |
| Auth & Session | Cookies set HttpOnly; Secure in prod mode |  |  |
| Access Control | RBAC enforced on every protected page |  |  |
| Access Control | Anti-IDOR: object ownership checks on CRUD |  |  |
| Error Handling | Custom 400/403/404/500 pages; no stack traces |  |  |
| Sensitive Data | Passwords hashed (Argon2) |  |  |
| Sensitive Data | No credentials/tokens logged |  |  |
| Config Security | .env used; DEBUG off in prod; secret key not committed |  |  |
| Logging | Login attempts and important actions logged; admin can view logs |  |  |
| Dependencies | Requirements pinned; pip-audit run and recorded |  |  |
| Output Encoding | Templates auto-escape; no unsafe rendering of user input |  |  |
