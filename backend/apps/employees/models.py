from django.db import models
from apps.users.models import User
from apps.master_data.models import Grade, Designation, Location, EmploymentType


class Employee(models.Model):
    class Status(models.TextChoices):
        ACTIVE = 'ACTIVE', 'Active'
        INACTIVE = 'INACTIVE', 'Inactive'
        TERMINATED = 'TERMINATED', 'Terminated'

    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='employee_profile')
    employee_id = models.CharField(max_length=50, unique=True, db_index=True)
    grade = models.ForeignKey(Grade, on_delete=models.PROTECT, related_name='employees')
    designation = models.ForeignKey(Designation, on_delete=models.PROTECT, related_name='employees')
    location = models.ForeignKey(Location, on_delete=models.PROTECT, related_name='employees')
    employment_type = models.ForeignKey(EmploymentType, on_delete=models.PROTECT, related_name='employees')
    job_start_date = models.DateField()
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.ACTIVE)
    supervisor = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='subordinates',
        limit_choices_to={'role': 'SUPERVISOR'}
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'employees'
        ordering = ['employee_id']

    def __str__(self):
        return f"{self.employee_id} - {self.user.full_name}"

    @property
    def job_length_years(self):
        from datetime import date
        if self.job_start_date:
            delta = date.today() - self.job_start_date
            return delta.days / 365.25
        return 0
