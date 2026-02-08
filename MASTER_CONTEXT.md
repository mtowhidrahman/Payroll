# MASTER CONTEXT — PAYROLL & TAX SYSTEM

## 1. SYSTEM OVERVIEW
This is a production-grade Payroll, Tax, Provident Fund, and Gratuity system
for a large organization in Bangladesh.

Primary goal:
- Highly configurable
- Rule-driven
- No hardcoded business logic
- Backend-first (API driven)
- Frontend only for API usage & validation

---

## 2. TECH STACK

### Backend (Primary Focus)
- Python
- Django
- Django REST Framework (DRF)
- PostgreSQL

### Frontend (Secondary / Minimal)
- Next.js
- TypeScript
- Minimal UI (forms, tables, dashboards)
- Purpose: API testing & operational usage

---

## 3. CORE DESIGN PRINCIPLES

- Everything must be configurable
- No percentage, limit, or rule is hardcoded
- All business rules must come from DB
- Approval flow must be extendable
- Clean architecture (models, services, APIs)

---

## 4. USER ROLES

- ADMIN
- SUPERVISOR (final approver for now)
- EMPLOYEE

Notes:
- Single login system
- Role is derived from JWT token
- Permissions enforced at API level
- Frontend routes guarded by role

---

## 5. AUTHENTICATION & AUTHORIZATION

- JWT based authentication
- One login API for all roles
- Token contains:
  - user_id
  - role
- DRF permissions control access
- Cursor must explain role-based flow after implementation

---

## 6. PAYROLL CONFIGURATION

All items below must be configurable from database:

- Salary structure
- Allowances
- Deductions
- Tax slabs & percentages
- Provident Fund:
  - Employee contribution %
  - Employer contribution %
  - Eligibility rules (job length based)
- Gratuity:
  - Eligibility rules
  - Calculation rules

Rules example:
- If job length < 1 year → only employee PF balance
- Supervisor is final approver for now

---

## 7. ATTENDANCE

- Attendance is manual for now
- Data stored in DB
- Used for salary calculation
- Future automation possible

---

## 8. FRONTEND GUIDELINES

- Next.js with TypeScript
- Very minimal UI
- Pages:
  - Login
  - Role-based dashboard shell
  - Simple forms & tables
- No heavy design
- No animations
- Focus on functionality

---

## 9. DEVELOPMENT RULES FOR CURSOR

- This file is immutable system knowledge
- Read once, do not re-read unless explicitly instructed
- Follow backend-first approach
- Be token efficient
- Explain logic clearly after implementation
