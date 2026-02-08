from django.db import models
from decimal import Decimal


class TaxSlab(models.Model):
    financial_year = models.CharField(max_length=10, db_index=True)  # e.g., "2024-2025"
    slab_order = models.IntegerField()  # Order of slabs (1, 2, 3...)
    min_amount = models.DecimalField(max_digits=12, decimal_places=2)
    max_amount = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    tax_percentage = models.DecimalField(max_digits=5, decimal_places=2)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'tax_slabs'
        unique_together = ['financial_year', 'slab_order']
        ordering = ['financial_year', 'slab_order']

    def __str__(self):
        max_str = f" to {self.max_amount}" if self.max_amount else "+"
        return f"{self.financial_year} - {self.min_amount}{max_str} @ {self.tax_percentage}%"


class TaxConfig(models.Model):
    financial_year = models.CharField(max_length=10, unique=True, db_index=True)
    tax_free_threshold = models.DecimalField(max_digits=12, decimal_places=2, default=Decimal('300000.00'))
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'tax_configs'
        ordering = ['-financial_year']

    def __str__(self):
        return f"Tax Config {self.financial_year}"
