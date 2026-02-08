from decimal import Decimal
from datetime import date
from apps.pf.models import PFConfig, PFBalance
from apps.employees.models import Employee


class PFCalculator:
    @staticmethod
    def get_active_config():
        """Get active PF configuration"""
        today = date.today()
        try:
            return PFConfig.objects.filter(
                effective_from__lte=today,
                effective_to__gte=today,
                is_active=True
            ).latest('effective_from')
        except PFConfig.DoesNotExist:
            try:
                return PFConfig.objects.filter(
                    effective_from__lte=today,
                    effective_to__isnull=True,
                    is_active=True
                ).latest('effective_from')
            except PFConfig.DoesNotExist:
                return None

    @staticmethod
    def is_eligible(employee: Employee) -> bool:
        """Check if employee is eligible for PF"""
        config = PFCalculator.get_active_config()
        if not config:
            return False
        
        job_length_months = employee.job_length_years * 12
        return job_length_months >= config.eligibility_months

    @staticmethod
    def calculate_employee_contribution(basic_salary: Decimal, employee: Employee = None) -> Decimal:
        """Calculate employee PF contribution"""
        config = PFCalculator.get_active_config()
        if not config:
            return Decimal('0.00')
        
        if employee and not PFCalculator.is_eligible(employee):
            return Decimal('0.00')
        
        contribution = (basic_salary * config.employee_contribution_percentage) / Decimal('100.00')
        return contribution.round(2)

    @staticmethod
    def calculate_employer_contribution(basic_salary: Decimal, employee: Employee = None) -> Decimal:
        """Calculate employer PF contribution"""
        config = PFCalculator.get_active_config()
        if not config:
            return Decimal('0.00')
        
        if employee and not PFCalculator.is_eligible(employee):
            return Decimal('0.00')
        
        contribution = (basic_salary * config.employer_contribution_percentage) / Decimal('100.00')
        return contribution.round(2)

    @staticmethod
    def update_balance(employee: Employee, employee_contribution: Decimal, employer_contribution: Decimal):
        """Update PF balance for employee"""
        balance, created = PFBalance.objects.get_or_create(employee=employee)
        balance.employee_contribution += employee_contribution
        balance.employer_contribution += employer_contribution
        balance.total_balance = balance.employee_contribution + balance.employer_contribution
        balance.save()
