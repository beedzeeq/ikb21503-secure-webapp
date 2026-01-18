# Technical Report Outline (IKB21503)

Fill this using the official template in the brief.

## 1. Executive Summary
- What the system is (Secure Task Management)
- Key OWASP/ASVS controls implemented
- Summary of security tests (Bandit, pip-audit, OWASP ZAP) and outcomes
- GitHub usage summary

## 2. Introduction
- Background: security-by-design, OWASP Top 10/ASVS
- Scope: auth + RBAC + tasks CRUD + profile + audit logs
- Objectives

## 3. System Architecture + Data Flow Diagram
- Components: Browser, Django Web App, Database, (Docker Compose)
- Trust boundaries and data stores
- DFD Level 0 + Level 1 (see docs/dfd_text.md)

## 4. Secure Coding Implementation
- Input Validation
- Authentication & Session Security
- Access Control + Anti-IDOR
- Error Handling
- Sensitive Data Protection
- Configuration Security
- Logging & Monitoring
- Output Encoding / XSS

## 5. Security Testing & Results
- Manual checklist (docs/manual_code_review_checklist.md)
- SCA: pip-audit output
- Static analysis: Bandit output
- Dynamic: OWASP ZAP quick scan and mitigation notes

## 6. Screenshots of Working Application
- Login, Register, Tasks CRUD, Profile, Audit Logs, Error pages

## 7. GitHub Repository & Version Control
- Repo details, members, lecturer access
- Structure screenshot
- README screenshot
- Commit history screenshot
- (Optional) release notes

## 8. Results & Discussion
- What you learned / what improved

## 9. Conclusion

## 10. References

## 11. Appendices
- ZAP results
- Static analysis reports
- Commit history screenshot
