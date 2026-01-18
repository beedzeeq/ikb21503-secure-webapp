# Data Flow Diagram (Text)

## Level 0 (Context Diagram)
External Entity:
- E1: User (Browser)

Process:
- P0: Secure Task Management Web App (Django)

Data Stores:
- D1: Application Database (SQLite/Postgres)

Data Flows:
- E1 -> P0: HTTP requests (register/login/tasks/profile)
- P0 -> E1: HTML responses (escaped templates) + cookies (session)
- P0 <-> D1: ORM queries (users, tasks, audit logs)

Trust Boundary:
- TB1: Browser/Internet boundary at the Django server

## Level 1 (Decomposition of P0)
Processes:
- P1: Authentication (Register/Login/Logout)
- P2: Authorization (RBAC enforcement)
- P3: Task CRUD (Create/Read/Update/Delete with ownership checks)
- P4: Profile Management
- P5: Audit Logging (login attempts + key actions)

Data Stores:
- D1: Users (Django auth tables)
- D2: Tasks (tasks_task)
- D3: Audit Logs (audit_auditlog)

Key Flows:
- E1 -> P1: Credentials; P1 -> D1: create/verify user
- P1 -> P5: log LOGIN_SUCCESS/FAIL, LOGOUT
- E1 -> P3: task data; P3 -> D2: CRUD; P3 -> P5: log TASK_* events
- E1 -> P4: profile data; P4 -> D1: update profile; P4 -> P5: log PROFILE_UPDATE
- Admin user -> P5: view audit logs (admin-only)
