# Complete Local Run & Verification Guide

## STEP 1: Backend Setup

### Commands:

```bash
# Navigate to backend
cd backend

# Activate virtualenv (Windows PowerShell)
.\venv\Scripts\Activate.ps1

# Or if using Git Bash / Linux
source ../venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Apply migrations
python manage.py migrate

# Verify database connection
python manage.py check --database default

# Start server
python manage.py runserver
```

### Verify Database:
```bash
# Check if tables exist
python manage.py showmigrations

# Should show all apps with [X] marks
```

## STEP 2: Create Demo Data

```bash
# Run demo data script
python manage.py shell < create_demo_data.py

# Or interactively:
python manage.py shell
# Then copy-paste content from create_demo_data.py
```

### What Gets Created:
- 1 Admin user
- 2 Supervisor users
- 5 Employee users
- Master data (Grades, Designations, Locations, EmploymentTypes)
- Salary structures with allowances
- Tax configuration and slabs
- PF configuration
- Gratuity configuration
- Leave types and balances
- Sample leave and loan requests

### Login Credentials:
- Admin: `admin@payroll.com` / `admin123`
- Supervisor 1: `supervisor1@payroll.com` / `super123`
- Supervisor 2: `supervisor2@payroll.com` / `super123`
- Employees: `employee1@payroll.com` to `employee5@payroll.com` / `emp123`

## STEP 3: Verify Modules

```bash
python manage.py shell < verify_modules.py
```

This shows:
- All installed apps
- Models and record counts
- User counts by role
- API endpoints
- Permission logic

## STEP 4: Test Payroll Calculation

```bash
python manage.py shell < test_payroll_calculation.py
```

This will:
- Calculate payroll for a sample employee
- Show complete breakdown (gross, deductions, net)
- Explain where calculation happens
- Show how rules are applied

## STEP 5: Create and Test Payroll Run

### Via Django Shell:
```python
python manage.py shell

from apps.payroll.models import PayrollRun
from apps.payroll.services.payroll_calculator import PayrollCalculator
from apps.employees.models import Employee
from apps.users.models import User
from datetime import date

# Get admin user
admin = User.objects.get(email='admin@payroll.com')

# Create payroll run
run = PayrollRun.objects.create(
    month=date.today().month,
    year=date.today().year,
    status='DRAFT',
    created_by=admin
)

# Calculate for all employees
for emp in Employee.objects.filter(status='ACTIVE'):
    try:
        PayrollCalculator.calculate(emp, run.month, run.year, run)
        print(f"✓ Calculated for {emp.employee_id}")
    except Exception as e:
        print(f"✗ Error for {emp.employee_id}: {e}")

# Check entries
print(f"Total entries: {run.entries.count()}")
```

### Via API (after server is running):
```bash
# Login as admin
curl -X POST http://localhost:8000/api/v1/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{"email": "admin@payroll.com", "password": "admin123"}'

# Save the access token, then:
curl -X POST http://localhost:8000/api/v1/payroll/payroll-runs/create_run/ \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"month": 1, "year": 2025}'
```

## STEP 6: Test Approval Flow

```python
# In Django shell
from apps.payroll.models import PayrollRun
from apps.users.models import User

# Get payroll run
run = PayrollRun.objects.first()

# Get supervisor
supervisor = User.objects.filter(role='SUPERVISOR').first()

# Approve (simulate API call)
run.status = 'APPROVED'
run.approved_by = supervisor
run.approved_at = date.today()
run.save()

# Lock
from datetime import datetime
run.status = 'LOCKED'
run.locked_at = datetime.now()
run.save()

# Verify PF balances updated
from apps.pf.models import PFBalance
for entry in run.entries.all():
    balance = PFBalance.objects.get(employee=entry.employee)
    print(f"{entry.employee.employee_id}: PF Balance = {balance.total_balance}")
```

## STEP 7: Frontend Setup

```bash
# Navigate to frontend
cd ../frontend

# Install dependencies
npm install

# Start dev server
npm run dev
```

Frontend will run at: `http://localhost:3000`

## STEP 8: Test Frontend Flow

1. **Login**: Go to `http://localhost:3000/login`
   - Login as admin: `admin@payroll.com` / `admin123`
   - Should redirect to `/dashboard/admin`

2. **Create Payroll Run**:
   - Click "Payroll Runs"
   - Click "Create Payroll Run"
   - Enter month and year
   - Click "Create"
   - Wait for calculation

3. **View Payroll Run**:
   - Click on a payroll run
   - See all entries with breakdown

4. **Approve (as Supervisor)**:
   - Logout
   - Login as `supervisor1@payroll.com` / `super123`
   - Go to Payroll Runs
   - Click "Approve" on a DRAFT run

5. **Lock**:
   - Click "Lock" on an APPROVED run

6. **Employee View**:
   - Logout
   - Login as `employee1@payroll.com` / `emp123`
   - Go to Payroll Runs
   - See only own payroll entries

## STEP 9: Integration Verification

### Test JWT Authentication:
```bash
# Login
TOKEN=$(curl -X POST http://localhost:8000/api/v1/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{"email": "admin@payroll.com", "password": "admin123"}' \
  | jq -r '.access')

# Use token
curl http://localhost:8000/api/v1/employees/employees/ \
  -H "Authorization: Bearer $TOKEN"
```

### Test Role Guards:
- Try accessing admin pages as employee (should redirect)
- Try creating payroll as employee (should get 403)
- Try approving as employee (should get 403)

### Test Error Handling:
- Invalid login (should get 401)
- Access without token (should get 401)
- Access with wrong role (should get 403)

## STEP 10: Final Verification Checklist

- [ ] Backend server runs without errors
- [ ] Database migrations applied
- [ ] Demo data created successfully
- [ ] Payroll calculation works
- [ ] Payroll run creation works
- [ ] Approval flow works
- [ ] Lock functionality works
- [ ] Frontend server runs
- [ ] Login works
- [ ] Role-based routing works
- [ ] API calls succeed
- [ ] Payroll data displays correctly
- [ ] JWT authentication works
- [ ] Role guards work
- [ ] Error handling works

## Troubleshooting

### Database Connection Error:
- Check PostgreSQL is running
- Verify `.env` file has correct credentials
- Check database `payroll_db` exists

### Migration Errors:
- Delete migration files (except `__init__.py`)
- Run `python manage.py makemigrations` again
- Run `python manage.py migrate`

### Import Errors:
- Ensure virtualenv is activated
- Run `pip install -r requirements.txt` again

### Frontend API Errors:
- Check backend server is running
- Verify API_BASE_URL in frontend
- Check CORS settings (if needed)
