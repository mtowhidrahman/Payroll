from django.db import models
from decimal import Decimal


class PFConfig(models.Model):
    name = models.CharField(max_length=100)
    employee_contribution_percentage = models.DecimalField(max_digits=5, decimal_places=2)
    employer_contribution_percentage = models.DecimalField(max_digits=5, decimal_places=2)
    eligibility_months = models.IntegerField(default=12, help_text="Minimum months of service required")
    is_active = models.BooleanField(default=True)
    effective_from = models.DateField()
    effective_to = models.DateField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'pf_configs'
        ordering = ['-effective_from']

    def __str__(self):
        return f"PF Config - Emp: {self.employee_contribution_percentage}%, Emp: {self.employer_contribution_percentage}%"


class PFBalance(models.Model):
    employee = models.OneToOneField('employees.Employee', on_delete=models.CASCADE, related_name='pf_balance')
    employee_contribution = models.DecimalField(max_digits=12, decimal_places=2, default=Decimal('0.00'))
    employer_contribution = models.DecimalField(max_digits=12, decimal_places=2, default=Decimal('0.00'))
    total_balance = models.DecimalField(max_digits=12, decimal_places=2, default=Decimal('0.00'))
    last_updated = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'pf_balances'

    def __str__(self):
        return f"{self.employee.employee_id} - PF Balance: {self.total_balance}"
