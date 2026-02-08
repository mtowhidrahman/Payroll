from django.db import models
from decimal import Decimal
from apps.employees.models import Employee
from apps.master_data.models import Grade


class AllowanceType(models.Model):
    name = models.CharField(max_length=100, unique=True)
    code = models.CharField(max_length=20, unique=True, db_index=True)
    description = models.TextField(blank=True, null=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'allowance_types'
        ordering = ['name']

    def __str__(self):
        return f"{self.code} - {self.name}"


class DeductionType(models.Model):
    name = models.CharField(max_length=100, unique=True)
    code = models.CharField(max_length=20, unique=True, db_index=True)
    description = models.TextField(blank=True, null=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'deduction_types'
        ordering = ['name']

    def __str__(self):
        return f"{self.code} - {self.name}"


class SalaryStructure(models.Model):
    grade = models.OneToOneField(Grade, on_delete=models.CASCADE, related_name='salary_structure')
    basic_salary = models.DecimalField(max_digits=12, decimal_places=2)
    is_active = models.BooleanField(default=True)
    effective_from = models.DateField()
    effective_to = models.DateField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'salary_structures'
        ordering = ['-effective_from']

    def __str__(self):
        return f"{self.grade.code} - Basic: {self.basic_salary}"


class SalaryAllowance(models.Model):
    salary_structure = models.ForeignKey(SalaryStructure, on_delete=models.CASCADE, related_name='allowances')
    allowance_type = models.ForeignKey(AllowanceType, on_delete=models.PROTECT)
    amount = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    percentage = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True, help_text="Percentage of basic salary")
    is_active = models.BooleanField(default=True)

    class Meta:
        db_table = 'salary_allowances'
        unique_together = ['salary_structure', 'allowance_type']

    def __str__(self):
        return f"{self.salary_structure.grade.code} - {self.allowance_type.name}"


class SalaryDeduction(models.Model):
    salary_structure = models.ForeignKey(SalaryStructure, on_delete=models.CASCADE, related_name='deductions')
    deduction_type = models.ForeignKey(DeductionType, on_delete=models.PROTECT)
    amount = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    percentage = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True, help_text="Percentage of basic salary")
    is_active = models.BooleanField(default=True)

    class Meta:
        db_table = 'salary_deductions'
        unique_together = ['salary_structure', 'deduction_type']

    def __str__(self):
        return f"{self.salary_structure.grade.code} - {self.deduction_type.name}"


class PayrollRun(models.Model):
    class Status(models.TextChoices):
        DRAFT = 'DRAFT', 'Draft'
        PENDING_APPROVAL = 'PENDING_APPROVAL', 'Pending Approval'
        APPROVED = 'APPROVED', 'Approved'
        LOCKED = 'LOCKED', 'Locked'
        REJECTED = 'REJECTED', 'Rejected'

    month = models.IntegerField()  # 1-12
    year = models.IntegerField()
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.DRAFT)
    created_by = models.ForeignKey('users.User', on_delete=models.PROTECT, related_name='created_payroll_runs')
    approved_by = models.ForeignKey(
        'users.User',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='approved_payroll_runs',
        limit_choices_to={'role': 'SUPERVISOR'}
    )
    approved_at = models.DateTimeField(null=True, blank=True)
    locked_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'payroll_runs'
        unique_together = ['month', 'year']
        ordering = ['-year', '-month']

    def __str__(self):
        return f"Payroll {self.month}/{self.year} - {self.status}"


class PayrollEntry(models.Model):
    payroll_run = models.ForeignKey(PayrollRun, on_delete=models.CASCADE, related_name='entries')
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, related_name='payroll_entries')
    
    # Earnings
    basic_salary = models.DecimalField(max_digits=12, decimal_places=2)
    total_allowances = models.DecimalField(max_digits=12, decimal_places=2, default=Decimal('0.00'))
    gross_salary = models.DecimalField(max_digits=12, decimal_places=2)
    
    # Deductions
    tax_amount = models.DecimalField(max_digits=12, decimal_places=2, default=Decimal('0.00'))
    pf_employee = models.DecimalField(max_digits=12, decimal_places=2, default=Decimal('0.00'))
    pf_employer = models.DecimalField(max_digits=12, decimal_places=2, default=Decimal('0.00'))
    gratuity = models.DecimalField(max_digits=12, decimal_places=2, default=Decimal('0.00'))
    loan_installment = models.DecimalField(max_digits=12, decimal_places=2, default=Decimal('0.00'))
    leave_deduction = models.DecimalField(max_digits=12, decimal_places=2, default=Decimal('0.00'))
    total_deductions = models.DecimalField(max_digits=12, decimal_places=2, default=Decimal('0.00'))
    
    # Net
    net_payable = models.DecimalField(max_digits=12, decimal_places=2)
    
    # Attendance
    days_present = models.IntegerField(default=0)
    days_absent = models.IntegerField(default=0)
    days_leave = models.IntegerField(default=0)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'payroll_entries'
        unique_together = ['payroll_run', 'employee']
        ordering = ['employee__employee_id']

    def __str__(self):
        return f"{self.employee.employee_id} - {self.payroll_run.month}/{self.payroll_run.year}"
