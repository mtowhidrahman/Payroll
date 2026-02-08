from decimal import Decimal
from datetime import date
from apps.tax.models import TaxSlab, TaxConfig


class TaxCalculator:
    @staticmethod
    def get_active_config(financial_year: str = None):
        """Get active tax configuration for a financial year"""
        if not financial_year:
            # Determine current financial year (Bangladesh: July to June)
            today = date.today()
            if today.month >= 7:
                financial_year = f"{today.year}-{today.year + 1}"
            else:
                financial_year = f"{today.year - 1}-{today.year}"
        
        try:
            return TaxConfig.objects.get(financial_year=financial_year, is_active=True)
        except TaxConfig.DoesNotExist:
            return None

    @staticmethod
    def get_slabs(financial_year: str = None):
        """Get active tax slabs for a financial year"""
        if not financial_year:
            today = date.today()
            if today.month >= 7:
                financial_year = f"{today.year}-{today.year + 1}"
            else:
                financial_year = f"{today.year - 1}-{today.year}"
        
        return TaxSlab.objects.filter(
            financial_year=financial_year,
            is_active=True
        ).order_by('slab_order')

    @staticmethod
    def calculate_annual_tax(annual_income: Decimal, financial_year: str = None) -> Decimal:
        """
        Calculate annual tax based on progressive slab system (Bangladesh)
        Returns total annual tax amount
        """
        config = TaxCalculator.get_active_config(financial_year)
        if not config:
            return Decimal('0.00')
        
        # Apply tax-free threshold
        taxable_income = annual_income - config.tax_free_threshold
        if taxable_income <= 0:
            return Decimal('0.00')
        
        slabs = TaxCalculator.get_slabs(financial_year)
        total_tax = Decimal('0.00')
        remaining_income = taxable_income
        
        for slab in slabs:
            if remaining_income <= 0:
                break
            
            # Calculate slab range
            slab_min = slab.min_amount
            slab_max = slab.max_amount if slab.max_amount else Decimal('999999999.00')
            
            # Income in this slab
            income_in_slab = min(remaining_income, slab_max - slab_min + Decimal('1.00'))
            if income_in_slab > 0:
                tax_in_slab = (income_in_slab * slab.tax_percentage) / Decimal('100.00')
                total_tax += tax_in_slab
                remaining_income -= income_in_slab
        
        return total_tax

    @staticmethod
    def calculate_monthly_tax(monthly_income: Decimal, financial_year: str = None) -> Decimal:
        """
        Calculate monthly tax from monthly income
        Converts to annual, calculates tax, then converts back to monthly
        """
        annual_income = monthly_income * Decimal('12.00')
        annual_tax = TaxCalculator.calculate_annual_tax(annual_income, financial_year)
        monthly_tax = annual_tax / Decimal('12.00')
        return monthly_tax.round(2)
