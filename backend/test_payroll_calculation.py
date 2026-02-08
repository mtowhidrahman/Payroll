"""
Payroll Calculation Verification Script
Run: python manage.py shell < test_payroll_calculation.py
"""
from datetime import date
from decimal import Decimal
from apps.employees.models import Employee
from apps.payroll.models import PayrollRun
from apps.payroll.services.payroll_calculator import PayrollCalculator

print("=" * 60)
print("PAYROLL CALCULATION ENGINE VERIFICATION")
print("=" * 60)

# Get an active employee
employee = Employee.objects.filter(status='ACTIVE').first()

if not employee:
    print("ERROR: No active employees found. Run create_demo_data.py first.")
    exit()

print(f"\nTesting with Employee: {employee.employee_id} - {employee.user.full_name}")
print(f"Grade: {employee.grade.code}")
print(f"Job Start Date: {employee.job_start_date}")
print(f"Job Length: {employee.job_length_years:.2f} years")

# Test calculation for current month
current_month = date.today().month
current_year = date.today().year

print(f"\nCalculating payroll for: {current_month}/{current_year}")

try:
    # Calculate without saving (preview)
    entry = PayrollCalculator.calculate(employee, current_month, current_year)
    
    print("\n" + "=" * 60)
    print("CALCULATION BREAKDOWN")
    print("=" * 60)
    print(f"\nEARNINGS:")
    print(f"  Basic Salary:        ৳{entry.basic_salary:,.2f}")
    print(f"  Total Allowances:    ৳{entry.total_allowances:,.2f}")
    print(f"  Gross Salary:        ৳{entry.gross_salary:,.2f}")
    
    print(f"\nDEDUCTIONS:")
    print(f"  Tax:                 ৳{entry.tax_amount:,.2f}")
    print(f"  PF (Employee):       ৳{entry.pf_employee:,.2f}")
    print(f"  PF (Employer):       ৳{entry.pf_employer:,.2f}")
    print(f"  Gratuity:            ৳{entry.gratuity:,.2f}")
    print(f"  Loan Installment:    ৳{entry.loan_installment:,.2f}")
    print(f"  Leave Deduction:     ৳{entry.leave_deduction:,.2f}")
    print(f"  Total Deductions:    ৳{entry.total_deductions:,.2f}")
    
    print(f"\nNET PAYABLE:           ৳{entry.net_payable:,.2f}")
    
    print(f"\nATTENDANCE:")
    print(f"  Days Present:        {entry.days_present}")
    print(f"  Days Absent:         {entry.days_absent}")
    print(f"  Days Leave:          {entry.days_leave}")
    
    print("\n" + "=" * 60)
    print("CALCULATION SOURCE:")
    print("=" * 60)
    print("File: apps/payroll/services/payroll_calculator.py")
    print("Method: PayrollCalculator.calculate()")
    print("\nHow it works:")
    print("1. Gets salary structure from employee's grade")
    print("2. Calculates basic salary + allowances = gross")
    print("3. Calls TaxCalculator for tax (progressive slabs)")
    print("4. Calls PFCalculator for PF (if eligible)")
    print("5. Calls GratuityCalculator for gratuity (if eligible)")
    print("6. Gets loan installments from active loans")
    print("7. Calculates leave deductions for unpaid leaves")
    print("8. Calculates net = gross - all deductions")
    print("\nAll rules come from database:")
    print("- Salary structure: apps/payroll/models.py (SalaryStructure)")
    print("- Tax slabs: apps/tax/models.py (TaxSlab)")
    print("- PF config: apps/pf/models.py (PFConfig)")
    print("- Gratuity config: apps/gratuity/models.py (GratuityConfig)")
    
except Exception as e:
    print(f"\nERROR: {str(e)}")
    import traceback
    traceback.print_exc()

print("\n" + "=" * 60)
