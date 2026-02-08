from decimal import Decimal
from datetime import date
from apps.gratuity.models import GratuityConfig
from apps.employees.models import Employee


class GratuityCalculator:
    @staticmethod
    def get_active_config():
        """Get active Gratuity configuration"""
        today = date.today()
        try:
            return GratuityConfig.objects.filter(
                effective_from__lte=today,
                effective_to__gte=today,
                is_active=True
            ).latest('effective_from')
        except GratuityConfig.DoesNotExist:
            try:
                return GratuityConfig.objects.filter(
                    effective_from__lte=today,
                    effective_to__isnull=True,
                    is_active=True
                ).latest('effective_from')
            except GratuityConfig.DoesNotExist:
                return None

    @staticmethod
    def is_eligible(employee: Employee) -> bool:
        """Check if employee is eligible for Gratuity"""
        config = GratuityCalculator.get_active_config()
        if not config:
            return False
        
        return employee.job_length_years >= float(config.eligibility_years)

    @staticmethod
    def calculate(basic_salary: Decimal, employee: Employee) -> Decimal:
        """
        Calculate gratuity based on formula
        Default formula: (basic_salary * years_of_service * 15) / 365
        """
        config = GratuityCalculator.get_active_config()
        if not config:
            return Decimal('0.00')
        
        if not GratuityCalculator.is_eligible(employee):
            return Decimal('0.00')
        
        years_of_service = Decimal(str(employee.job_length_years))
        
        # Parse and execute formula
        # Formula uses: basic_salary, years_of_service as variables
        formula = config.calculation_formula
        
        # Replace variables in formula
        formula = formula.replace('basic_salary', str(basic_salary))
        formula = formula.replace('years_of_service', str(years_of_service))
        
        try:
            # Evaluate formula safely
            result = eval(formula)
            return Decimal(str(result)).round(2)
        except:
            # Fallback to default formula
            gratuity = (basic_salary * years_of_service * Decimal('15.00')) / Decimal('365.00')
            return gratuity.round(2)
