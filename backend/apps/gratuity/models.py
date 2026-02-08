from django.db import models
from decimal import Decimal


class GratuityConfig(models.Model):
    name = models.CharField(max_length=100)
    eligibility_years = models.DecimalField(max_digits=5, decimal_places=2, default=Decimal('5.00'), help_text="Minimum years of service")
    calculation_formula = models.CharField(
        max_length=50,
        default='(basic_salary * years_of_service * 15) / 365',
        help_text="Formula: Use basic_salary, years_of_service as variables"
    )
    is_active = models.BooleanField(default=True)
    effective_from = models.DateField()
    effective_to = models.DateField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'gratuity_configs'
        ordering = ['-effective_from']

    def __str__(self):
        return f"Gratuity Config - Eligibility: {self.eligibility_years} years"
