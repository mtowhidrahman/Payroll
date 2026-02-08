# Payroll Engine - Complete Implementation Summary

## ✅ Completed Backend Implementation

### 1. Models Created

#### Employee Management (`apps/employees`)
- **Employee**: Profile linked to User, with Grade, Designation, Location, EmploymentType
- Supervisor relationship for approval workflows
- Job length calculation for PF/Gratuity eligibility

#### Payroll (`apps/payroll`)
- **AllowanceType**: Configurable allowance types
- **DeductionType**: Configurable deduction types
- **SalaryStructure**: Grade-based salary with basic salary
- **SalaryAllowance**: Allowances linked to salary structure (amount or percentage)
- **SalaryDeduction**: Deductions linked to salary structure (amount or percentage)
- **PayrollRun**: Monthly payroll execution with status (DRAFT, PENDING_APPROVAL, APPROVED, LOCKED)
- **PayrollEntry**: Individual employee payroll with all calculations

#### Tax (`apps/tax`)
- **TaxConfig**: Financial year configuration with tax-free threshold
- **TaxSlab**: Progressive tax slabs (min, max, percentage)

#### PF (`apps/pf`)
- **PFConfig**: Employee/Employer contribution percentages, eligibility months
- **PFBalance**: Employee PF balance tracking

#### Gratuity (`apps/gratuity`)
- **GratuityConfig**: Eligibility years, calculation formula (configurable)

#### Leave (`apps/leave`)
- **LeaveType**: Leave types with max days, paid/unpaid
- **LeaveRequest**: Leave applications with approval workflow
- **LeaveBalance**: Annual leave balance tracking

#### Loan (`apps/loan`)
- **LoanRequest**: Loan applications with installments, approval workflow

#### Attendance (`apps/attendance`)
- **Attendance**: Daily attendance tracking (PRESENT, ABSENT, LEAVE, HALF_DAY)

### 2. Calculation Services

#### Tax Calculator (`apps/tax/services.py`)
- `calculate_annual_tax()`: Progressive slab calculation
- `calculate_monthly_tax()`: Monthly tax from annual
- Bangladesh financial year support (July-June)
- Tax-free threshold application

#### PF Calculator (`apps/pf/services.py`)
- `is_eligible()`: Job length-based eligibility check
- `calculate_employee_contribution()`: Employee PF calculation
- `calculate_employer_contribution()`: Employer PF calculation
- `update_balance()`: PF balance update after payroll lock

#### Gratuity Calculator (`apps/gratuity/services.py`)
- `is_eligible()`: Years of service eligibility check
- `calculate()`: Formula-based gratuity calculation (configurable)

#### Payroll Calculator (`apps/payroll/services/payroll_calculator.py`)
**Main calculation engine:**
- `calculate()`: Complete payroll calculation for employee
- Calculates:
  - Basic salary from salary structure
  - Allowances (amount or percentage-based)
  - Gross salary
  - Tax (via TaxCalculator)
  - PF (via PFCalculator)
  - Gratuity (via GratuityCalculator)
  - Loan installments
  - Leave deductions (unpaid leaves)
  - Attendance adjustments
  - Net payable

### 3. Backend APIs Created

#### Employee APIs (`/api/v1/employees/`)
- `GET /employees/` - List employees (ADMIN: all, SUPERVISOR: subordinates, EMPLOYEE: own)
- `POST /employees/` - Create employee (ADMIN only)
- `GET /employees/{id}/` - Get employee details
- `PUT /employees/{id}/` - Update employee (ADMIN only)
- `GET /employees/my_profile/` - Get current user's profile
- `GET /employees/subordinates/` - Get supervisor's subordinates

#### Payroll APIs (`/api/v1/payroll/`)
- **Allowance Types**: CRUD (ADMIN only)
- **Deduction Types**: CRUD (ADMIN only)
- **Salary Structures**: CRUD (ADMIN only)
- **Payroll Runs**:
  - `GET /payroll-runs/` - List payrolls (role-based filtering)
  - `POST /payroll-runs/create_run/` - Create new payroll run (ADMIN only)
  - `POST /payroll-runs/{id}/approve/` - Approve payroll (SUPERVISOR/ADMIN)
  - `POST /payroll-runs/{id}/lock/` - Lock payroll (SUPERVISOR/ADMIN)
  - `POST /payroll-runs/{id}/recalculate/` - Recalculate (ADMIN only)
- **Payroll Entries**: Read-only (role-based access)

### 4. Role-Based Permissions

- **IsAdminOrReadOnly**: ADMIN can CRUD, others read-only
- **IsSupervisorOrAdmin**: SUPERVISOR/ADMIN can approve
- **IsEmployeeOrSupervisor**: Employee sees own, Supervisor sees subordinates

## 🔄 Remaining Backend APIs (To Be Implemented)

### Tax APIs (`/api/v1/tax/`)
- TaxConfig CRUD (ADMIN only)
- TaxSlab CRUD (ADMIN only)

### PF APIs (`/api/v1/pf/`)
- PFConfig CRUD (ADMIN only)
- PFBalance view (Employee: own, Supervisor: subordinates)

### Gratuity APIs (`/api/v1/gratuity/`)
- GratuityConfig CRUD (ADMIN only)

### Leave APIs (`/api/v1/leave/`)
- LeaveType CRUD (ADMIN only)
- LeaveRequest CRUD (Employee: create own, Supervisor: approve)
- LeaveBalance view (Employee: own)

### Loan APIs (`/api/v1/loan/`)
- LoanRequest CRUD (Employee: create own, Supervisor: approve)

### Attendance APIs (`/api/v1/attendance/`)
- Attendance CRUD (ADMIN: all, Employee: own)

## 📱 Frontend Implementation Status

### ✅ Completed
- Login page
- Role-based dashboards
- Master data pages (Grades, Designations, Locations, EmploymentTypes)

### 🔄 To Be Implemented
- Employee profile page
- Payroll pages (run creation, preview, approval, history)
- Leave management pages
- Loan management pages
- Tax/PF/Gratuity configuration pages (Admin)
- Salary structure configuration pages (Admin)
- Attendance pages

## 🎯 Payroll Flow Explanation

### End-to-End Flow

#### 1. Admin Setup (Configuration)
1. Admin creates/updates:
   - Salary Structures (Grade → Basic Salary → Allowances/Deductions)
   - Tax Config & Slabs (Financial year, progressive rates)
   - PF Config (Contribution percentages, eligibility)
   - Gratuity Config (Eligibility, formula)

#### 2. Employee Management
1. Admin creates Employee profile
2. Links to User, Grade, Designation, Location, EmploymentType
3. Assigns Supervisor

#### 3. Monthly Payroll Process

**Step 1: Create Payroll Run (Admin)**
- Admin calls `POST /api/v1/payroll/payroll-runs/create_run/`
- System:
  - Creates PayrollRun with status DRAFT
  - For each active employee:
    - Gets salary structure from employee's grade
    - Calculates basic salary + allowances = gross
    - Calculates tax (progressive slabs)
    - Calculates PF (if eligible)
    - Calculates Gratuity (if eligible)
    - Gets loan installments
    - Gets leave deductions
    - Calculates net payable
    - Creates PayrollEntry

**Step 2: Preview & Review (Admin/Supervisor)**
- View payroll entries
- Check calculations
- Recalculate if needed (ADMIN only)

**Step 3: Approval (Supervisor)**
- Supervisor calls `POST /api/v1/payroll/payroll-runs/{id}/approve/`
- Status changes to APPROVED
- Supervisor can review all entries for their subordinates

**Step 4: Lock (Supervisor/Admin)**
- Supervisor/Admin calls `POST /api/v1/payroll/payroll-runs/{id}/lock/`
- Status changes to LOCKED
- PF balances updated
- Payroll becomes immutable

**Step 5: Employee View**
- Employee can view their payroll history
- See breakdown: gross, deductions, net

### How Components Interact

#### Tax Calculation
- Uses annual income (monthly × 12)
- Applies tax-free threshold
- Applies progressive slabs
- Returns monthly tax

#### PF Calculation
- Checks eligibility (job length >= eligibility_months)
- Calculates employee contribution (% of basic)
- Calculates employer contribution (% of basic)
- Updates balance on payroll lock

#### Gratuity Calculation
- Checks eligibility (job length >= eligibility_years)
- Uses configurable formula
- Default: (basic_salary × years × 15) / 365
- Returns monthly portion

#### Leave Integration
- Unpaid leaves deduct from salary
- Daily salary = basic_salary / days_in_month
- Deduction = daily_salary × unpaid_days

#### Loan Integration
- Active loans with remaining installments
- Monthly installment deducted from salary
- Tracks remaining installments

## 🔐 Security & Access Control

### JWT Authentication
- Single login for all roles
- Token contains: user_id, role
- All APIs require authentication

### Role-Based Access
- **ADMIN**: Full access to all features
- **SUPERVISOR**: 
  - View/approve subordinates' payrolls
  - Approve leaves/loans
  - View subordinates' data
- **EMPLOYEE**:
  - View own profile, payroll, leave, loan
  - Apply for leave/loan
  - View own attendance

## 📊 Database Schema Summary

### Key Relationships
- User → Employee (OneToOne)
- Employee → Grade, Designation, Location, EmploymentType (ForeignKey)
- Employee → Supervisor (ForeignKey to User)
- Grade → SalaryStructure (OneToOne)
- SalaryStructure → SalaryAllowance, SalaryDeduction (ForeignKey)
- PayrollRun → PayrollEntry (ForeignKey)
- PayrollEntry → Employee (ForeignKey)
- LeaveRequest → Employee, Supervisor (ForeignKey)
- LoanRequest → Employee, Supervisor (ForeignKey)
- Attendance → Employee (ForeignKey)

## 🚀 Next Steps

1. **Complete Remaining APIs**: Tax, PF, Gratuity, Leave, Loan, Attendance
2. **Frontend Pages**: Implement all frontend pages for complete workflow
3. **Testing**: End-to-end testing of payroll flow
4. **Documentation**: API documentation, user guides

## 📝 Notes

- All calculations are database-driven (no hardcoded values)
- All percentages and rules come from database
- Service layer pattern for reusable calculations
- Role-based permissions at API level
- Frontend validates but backend enforces
