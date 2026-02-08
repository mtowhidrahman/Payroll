from decimal import Decimal
from datetime import date, datetime
from apps.employees.models import Employee
from apps.payroll.models import SalaryStructure, PayrollRun, PayrollEntry
from apps.tax.services import TaxCalculator
from apps.pf.services import PFCalculator
from apps.gratuity.services import GratuityCalculator
from apps.leave.models import LeaveRequest
from apps.loan.models import LoanRequest
from apps.attendance.models import Attendance


class PayrollCalculator:
    @staticmethod
    def get_salary_structure(employee: Employee, month: int, year: int) -> SalaryStructure:
        """Get active salary structure for employee's grade"""
        target_date = date(year, month, 1)
        try:
            return SalaryStructure.objects.filter(
                grade=employee.grade,
                effective_from__lte=target_date,
                effective_to__gte=target_date,
                is_active=True
            ).latest('effective_from')
        except SalaryStructure.DoesNotExist:
            try:
                return SalaryStructure.objects.filter(
                    grade=employee.grade,
                    effective_from__lte=target_date,
                    effective_to__isnull=True,
                    is_active=True
                ).latest('effective_from')
            except SalaryStructure.DoesNotExist:
                raise ValueError(f"No active salary structure found for grade {employee.grade.code}")

    @staticmethod
    def calculate_allowances(salary_structure: SalaryStructure, basic_salary: Decimal) -> Decimal:
        """Calculate total allowances"""
        total = Decimal('0.00')
        for allowance in salary_structure.allowances.filter(is_active=True):
            if allowance.amount:
                total += allowance.amount
            elif allowance.percentage:
                total += (basic_salary * allowance.percentage) / Decimal('100.00')
        return total.round(2)

    @staticmethod
    def calculate_deductions(salary_structure: SalaryStructure, basic_salary: Decimal) -> Decimal:
        """Calculate total deductions from salary structure (excluding tax, PF, etc.)"""
        total = Decimal('0.00')
        for deduction in salary_structure.deductions.filter(is_active=True):
            if deduction.amount:
                total += deduction.amount
            elif deduction.percentage:
                total += (basic_salary * deduction.percentage) / Decimal('100.00')
        return total.round(2)

    @staticmethod
    def get_attendance_data(employee: Employee, month: int, year: int) -> dict:
        """Get attendance data for the month"""
        from calendar import monthrange
        days_in_month = monthrange(year, month)[1]
        
        attendances = Attendance.objects.filter(
            employee=employee,
            date__year=year,
            date__month=month
        )
        
        days_present = attendances.filter(status='PRESENT').count()
        days_absent = attendances.filter(status='ABSENT').count()
        days_leave = attendances.filter(status='LEAVE').count()
        days_half = attendances.filter(status='HALF_DAY').count()
        
        # Half days count as 0.5
        days_present += Decimal(str(days_half)) * Decimal('0.5')
        
        return {
            'days_present': int(days_present),
            'days_absent': days_absent,
            'days_leave': days_leave,
            'total_days': days_in_month
        }

    @staticmethod
    def calculate_leave_deduction(employee: Employee, month: int, year: int, basic_salary: Decimal) -> Decimal:
        """Calculate salary deduction for unpaid leaves"""
        from calendar import monthrange
        days_in_month = monthrange(year, month)[1]
        
        # Get approved unpaid leaves for the month
        unpaid_leaves = LeaveRequest.objects.filter(
            employee=employee,
            start_date__year=year,
            start_date__month=month,
            status='APPROVED',
            leave_type__is_paid=False
        )
        
        total_unpaid_days = 0
        for leave in unpaid_leaves:
            # Calculate days in this month
            if leave.start_date.month == month and leave.end_date.month == month:
                total_unpaid_days += leave.days
            elif leave.start_date.month == month:
                total_unpaid_days += (days_in_month - leave.start_date.day + 1)
            elif leave.end_date.month == month:
                total_unpaid_days += leave.end_date.day
        
        if total_unpaid_days > 0:
            daily_salary = basic_salary / Decimal(str(days_in_month))
            return (daily_salary * Decimal(str(total_unpaid_days))).round(2)
        
        return Decimal('0.00')

    @staticmethod
    def calculate_loan_installment(employee: Employee, month: int, year: int) -> Decimal:
        """Calculate loan installment for the month"""
        active_loans = LoanRequest.objects.filter(
            employee=employee,
            status='ACTIVE',
            remaining_installments__gt=0
        )
        
        total_installment = Decimal('0.00')
        for loan in active_loans:
            total_installment += loan.installment_amount
        
        return total_installment.round(2)

    @staticmethod
    def calculate(employee: Employee, month: int, year: int, payroll_run: PayrollRun = None) -> PayrollEntry:
        """
        Main payroll calculation function
        Returns PayrollEntry with all calculations
        """
        # Get salary structure
        salary_structure = PayrollCalculator.get_salary_structure(employee, month, year)
        basic_salary = salary_structure.basic_salary
        
        # Calculate allowances
        total_allowances = PayrollCalculator.calculate_allowances(salary_structure, basic_salary)
        
        # Calculate gross salary
        gross_salary = basic_salary + total_allowances
        
        # Get attendance data
        attendance_data = PayrollCalculator.get_attendance_data(employee, month, year)
        
        # Calculate leave deduction
        leave_deduction = PayrollCalculator.calculate_leave_deduction(employee, month, year, basic_salary)
        
        # Adjust gross salary for attendance (if needed)
        # For now, we'll use full gross and deduct for unpaid leaves
        adjusted_gross = gross_salary - leave_deduction
        
        # Calculate tax (on annual basis, then monthly)
        annual_gross = adjusted_gross * Decimal('12.00')
        annual_tax = TaxCalculator.calculate_annual_tax(annual_gross)
        monthly_tax = (annual_tax / Decimal('12.00')).round(2)
        
        # Calculate PF
        pf_employee = PFCalculator.calculate_employee_contribution(basic_salary, employee)
        pf_employer = PFCalculator.calculate_employer_contribution(basic_salary, employee)
        
        # Calculate Gratuity (monthly portion)
        annual_gratuity = GratuityCalculator.calculate(basic_salary, employee)
        monthly_gratuity = (annual_gratuity / Decimal('12.00')).round(2) if annual_gratuity > 0 else Decimal('0.00')
        
        # Calculate loan installment
        loan_installment = PayrollCalculator.calculate_loan_installment(employee, month, year)
        
        # Calculate other deductions from salary structure
        other_deductions = PayrollCalculator.calculate_deductions(salary_structure, basic_salary)
        
        # Total deductions
        total_deductions = (
            monthly_tax +
            pf_employee +
            monthly_gratuity +
            loan_installment +
            leave_deduction +
            other_deductions
        ).round(2)
        
        # Net payable
        net_payable = (adjusted_gross - total_deductions).round(2)
        
        # Create or update payroll entry
        if payroll_run:
            entry, created = PayrollEntry.objects.get_or_create(
                payroll_run=payroll_run,
                employee=employee,
                defaults={
                    'basic_salary': basic_salary,
                    'total_allowances': total_allowances,
                    'gross_salary': gross_salary,
                    'tax_amount': monthly_tax,
                    'pf_employee': pf_employee,
                    'pf_employer': pf_employer,
                    'gratuity': monthly_gratuity,
                    'loan_installment': loan_installment,
                    'leave_deduction': leave_deduction,
                    'total_deductions': total_deductions,
                    'net_payable': net_payable,
                    'days_present': attendance_data['days_present'],
                    'days_absent': attendance_data['days_absent'],
                    'days_leave': attendance_data['days_leave'],
                }
            )
            if not created:
                # Update existing entry
                entry.basic_salary = basic_salary
                entry.total_allowances = total_allowances
                entry.gross_salary = gross_salary
                entry.tax_amount = monthly_tax
                entry.pf_employee = pf_employee
                entry.pf_employer = pf_employer
                entry.gratuity = monthly_gratuity
                entry.loan_installment = loan_installment
                entry.leave_deduction = leave_deduction
                entry.total_deductions = total_deductions
                entry.net_payable = net_payable
                entry.days_present = attendance_data['days_present']
                entry.days_absent = attendance_data['days_absent']
                entry.days_leave = attendance_data['days_leave']
                entry.save()
            
            return entry
        else:
            # Return calculated values without saving
            return PayrollEntry(
                employee=employee,
                basic_salary=basic_salary,
                total_allowances=total_allowances,
                gross_salary=gross_salary,
                tax_amount=monthly_tax,
                pf_employee=pf_employee,
                pf_employer=pf_employer,
                gratuity=monthly_gratuity,
                loan_installment=loan_installment,
                leave_deduction=leave_deduction,
                total_deductions=total_deductions,
                net_payable=net_payable,
                days_present=attendance_data['days_present'],
                days_absent=attendance_data['days_absent'],
                days_leave=attendance_data['days_leave'],
            )
