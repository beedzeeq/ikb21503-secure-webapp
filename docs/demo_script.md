# 5–10 Minute Demo Script

## 0:00–0:45 Overview
- Project title and objective
- Stack: Django + Docker Compose
- Key modules: auth, RBAC, tasks CRUD, profile, audit logs

## 0:45–2:30 Functional Demo
- Register a new user
- Login (normal user)
- Create a task, edit it, delete it
- Show profile page update

## 2:30–3:30 RBAC + Anti-IDOR
- Logout, login as admin
- Show admin sees all tasks
- Show audit log page is admin-only

## 3:30–5:30 Security Controls Walkthrough (OWASP/ASVS)
- Input validation: show form validators
- Injection prevention: ORM usage
- CSRF: show csrf_token in form
- Password hashing: Argon2 in settings
- Error handling: custom 404/403 pages

## 5:30–8:00 Security Testing Evidence
- Bandit: show results and any mitigations
- pip-audit: show dependency vulnerabilities (if any) and upgrades
- OWASP ZAP: show scan report and how you mitigated findings

## 8:00–9:30 Conclusion
- Summary of compliance and what you would improve next
