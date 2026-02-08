# PAYROLL RULES & ENGINE CONTEXT

This file defines payroll-specific business rules.

## Core Concepts

1. Employee Profile
- Linked to User
- Grade, Designation, Location, EmploymentType
- Job start date
- Current status

2. Salary Structure
- Basic salary
- Allowances (multiple, configurable)
- Deductions (multiple, configurable)

3. Provident Fund (PF)
- Employee contribution %
- Employer contribution %
- Eligibility based on job length
- If job length < 1 year → only employee balance

4. Gratuity
- Eligibility based on job length
- Rule-driven calculation

5. Approval Flow
- Supervisor is final approver for now
- Future multi-level possible

6. Payroll Calculation
- Attendance-adjusted salary
- Tax, PF, Gratuity deductions
- Net payable calculation

No UI logic.
No hardcoded percentages.
Everything configurable via DB.
