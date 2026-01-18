# Screenshots to Capture (Evidence)

## App Functionality
- Register page + successful registration
- Login page + successful login
- Failed login attempt (then show it appears in Audit Logs)
- Tasks list
- Create task
- Edit task
- Delete task
- Profile page + update

## Security Controls
- CSRF token present in forms (view-source or inspector)
- Session cookie flags (show settings + note prod mode)
- Custom error pages (visit /tasks/999999 as normal user, show 404)
- Audit log page (admin-only) + RBAC denial for normal user

## Security Testing
- Bandit output
- pip-audit output
- OWASP ZAP scan summary + finding list
- Evidence of mitigation (code snippet or setting)

## GitHub
- Repo main page (members, README)
- Repo structure
- Commit history
- (Optional) release tag
