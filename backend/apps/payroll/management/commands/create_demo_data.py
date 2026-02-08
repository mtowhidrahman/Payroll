from django.core.management.base import BaseCommand
from datetime import date, timedelta
from decimal import Decimal
from apps.users.models import User
from apps.master_data.models import Grade, Designation, Location, EmploymentType
from apps.employees.models import Employee
from apps.payroll.models import (
    AllowanceType, DeductionType, SalaryStructure,
    SalaryAllowance, SalaryDeduction
)
from apps.tax.models import TaxConfig, TaxSlab
from apps.pf.models import PFConfig
from apps.gratuity.models import GratuityConfig
from apps.leave.models import LeaveType, LeaveRequest, LeaveBalance
from apps.loan.models import LoanRequest


class Command(BaseCommand):
    help = 'Create demo data for payroll system'

    def handle(self, *args, **options):
        self.stdout.write("=" * 50)
        self.stdout.write("Creating Demo Data")
        self.stdout.write("=" * 50)

        # 1. Create Users
        self.stdout.write("\n1. Creating Users...")
        
        admin, created = User.objects.get_or_create(
            email='admin@payroll.com',
            defaults={
                'full_name': 'Admin User',
                'role': 'ADMIN',
                'is_active': True
            }
        )
        if created:
            admin.set_password('admin123')
            admin.save()
            self.stdout.write(self.style.SUCCESS(f"[OK] Created Admin: {admin.email}"))
        else:
            self.stdout.write(f"[OK] Admin exists: {admin.email}")

        supervisor1, created = User.objects.get_or_create(
            email='supervisor1@payroll.com',
            defaults={
                'full_name': 'Supervisor One',
                'role': 'SUPERVISOR',
                'is_active': True
            }
        )
        if created:
            supervisor1.set_password('super123')
            supervisor1.save()
            self.stdout.write(self.style.SUCCESS(f"[OK] Created Supervisor 1: {supervisor1.email}"))

        supervisor2, created = User.objects.get_or_create(
            email='supervisor2@payroll.com',
            defaults={
                'full_name': 'Supervisor Two',
                'role': 'SUPERVISOR',
                'is_active': True
            }
        )
        if created:
            supervisor2.set_password('super123')
            supervisor2.save()
            self.stdout.write(self.style.SUCCESS(f"[OK] Created Supervisor 2: {supervisor2.email}"))

        employee_users = []
        for i in range(1, 6):
            emp_user, created = User.objects.get_or_create(
                email=f'employee{i}@payroll.com',
                defaults={
                    'full_name': f'Employee {i}',
                    'role': 'EMPLOYEE',
                    'is_active': True
                }
            )
            if created:
                emp_user.set_password('emp123')
                emp_user.save()
            employee_users.append(emp_user)
            self.stdout.write(self.style.SUCCESS(f"[OK] Created Employee {i}: {emp_user.email}"))

        # 2. Create Master Data
        self.stdout.write("\n2. Creating Master Data...")
        
        grade_a, _ = Grade.objects.get_or_create(
            code='G-A',
            defaults={'name': 'Grade A', 'is_active': True}
        )
        grade_b, _ = Grade.objects.get_or_create(
            code='G-B',
            defaults={'name': 'Grade B', 'is_active': True}
        )
        self.stdout.write(self.style.SUCCESS(f"[OK] Created Grades: {grade_a.code}, {grade_b.code}"))

        desig1, _ = Designation.objects.get_or_create(
            code='DES-1',
            defaults={'name': 'Manager', 'grade': grade_a, 'is_active': True}
        )
        desig2, _ = Designation.objects.get_or_create(
            code='DES-2',
            defaults={'name': 'Executive', 'grade': grade_b, 'is_active': True}
        )
        self.stdout.write(self.style.SUCCESS(f"[OK] Created Designations: {desig1.name}, {desig2.name}"))

        loc1, _ = Location.objects.get_or_create(
            code='LOC-1',
            defaults={'name': 'Dhaka Office', 'is_active': True}
        )
        loc2, _ = Location.objects.get_or_create(
            code='LOC-2',
            defaults={'name': 'Chittagong Office', 'is_active': True}
        )
        self.stdout.write(self.style.SUCCESS(f"[OK] Created Locations: {loc1.name}, {loc2.name}"))

        emp_type1, _ = EmploymentType.objects.get_or_create(
            code='ET-1',
            defaults={'name': 'Permanent', 'is_active': True}
        )
        self.stdout.write(self.style.SUCCESS(f"[OK] Created Employment Type: {emp_type1.name}"))

        # 3. Create Salary Structures
        self.stdout.write("\n3. Creating Salary Structures...")
        
        housing, _ = AllowanceType.objects.get_or_create(
            code='ALL-HOUSING',
            defaults={'name': 'Housing Allowance', 'is_active': True}
        )
        transport, _ = AllowanceType.objects.get_or_create(
            code='ALL-TRANSPORT',
            defaults={'name': 'Transport Allowance', 'is_active': True}
        )

        salary_struct_a, _ = SalaryStructure.objects.get_or_create(
            grade=grade_a,
            defaults={
                'basic_salary': Decimal('50000.00'),
                'is_active': True,
                'effective_from': date.today() - timedelta(days=365)
            }
        )

        SalaryAllowance.objects.get_or_create(
            salary_structure=salary_struct_a,
            allowance_type=housing,
            defaults={'amount': Decimal('10000.00'), 'is_active': True}
        )
        SalaryAllowance.objects.get_or_create(
            salary_structure=salary_struct_a,
            allowance_type=transport,
            defaults={'amount': Decimal('5000.00'), 'is_active': True}
        )

        salary_struct_b, _ = SalaryStructure.objects.get_or_create(
            grade=grade_b,
            defaults={
                'basic_salary': Decimal('30000.00'),
                'is_active': True,
                'effective_from': date.today() - timedelta(days=365)
            }
        )

        SalaryAllowance.objects.get_or_create(
            salary_structure=salary_struct_b,
            allowance_type=housing,
            defaults={'amount': Decimal('5000.00'), 'is_active': True}
        )
        SalaryAllowance.objects.get_or_create(
            salary_structure=salary_struct_b,
            allowance_type=transport,
            defaults={'amount': Decimal('3000.00'), 'is_active': True}
        )

        self.stdout.write(self.style.SUCCESS(f"[OK] Created Salary Structures for {grade_a.code} and {grade_b.code}"))

        # 4. Create Tax Configuration
        self.stdout.write("\n4. Creating Tax Configuration...")
        
        tax_config, _ = TaxConfig.objects.get_or_create(
            financial_year='2024-2025',
            defaults={
                'tax_free_threshold': Decimal('300000.00'),
                'is_active': True
            }
        )

        slabs = [
            {'min': Decimal('0'), 'max': Decimal('300000'), 'percent': Decimal('0.00')},
            {'min': Decimal('300001'), 'max': Decimal('400000'), 'percent': Decimal('5.00')},
            {'min': Decimal('400001'), 'max': Decimal('700000'), 'percent': Decimal('10.00')},
            {'min': Decimal('700001'), 'max': Decimal('1100000'), 'percent': Decimal('15.00')},
            {'min': Decimal('1100001'), 'max': None, 'percent': Decimal('20.00')},
        ]

        for i, slab in enumerate(slabs, 1):
            TaxSlab.objects.get_or_create(
                financial_year='2024-2025',
                slab_order=i,
                defaults={
                    'min_amount': slab['min'],
                    'max_amount': slab['max'],
                    'tax_percentage': slab['percent'],
                    'is_active': True
                }
            )

        self.stdout.write(self.style.SUCCESS("[OK] Created Tax Configuration and Slabs"))

        # 5. Create PF Configuration
        self.stdout.write("\n5. Creating PF Configuration...")
        
        pf_config, _ = PFConfig.objects.get_or_create(
            name='Standard PF',
            defaults={
                'employee_contribution_percentage': Decimal('10.00'),
                'employer_contribution_percentage': Decimal('10.00'),
                'eligibility_months': 12,
                'is_active': True,
                'effective_from': date.today() - timedelta(days=365)
            }
        )
        self.stdout.write(self.style.SUCCESS("[OK] Created PF Configuration"))

        # 6. Create Gratuity Configuration
        self.stdout.write("\n6. Creating Gratuity Configuration...")
        
        gratuity_config, _ = GratuityConfig.objects.get_or_create(
            name='Standard Gratuity',
            defaults={
                'eligibility_years': Decimal('5.00'),
                'calculation_formula': '(basic_salary * years_of_service * 15) / 365',
                'is_active': True,
                'effective_from': date.today() - timedelta(days=365)
            }
        )
        self.stdout.write(self.style.SUCCESS("[OK] Created Gratuity Configuration"))

        # 7. Create Employees
        self.stdout.write("\n7. Creating Employees...")
        
        employees = []
        for i, emp_user in enumerate(employee_users, 1):
            grade = grade_a if i <= 2 else grade_b
            designation = desig1 if i <= 2 else desig2
            location = loc1 if i % 2 == 1 else loc2
            supervisor = supervisor1 if i <= 3 else supervisor2
            job_start = date.today() - timedelta(days=365 * (i + 1))
            
            emp, created = Employee.objects.get_or_create(
                user=emp_user,
                defaults={
                    'employee_id': f'EMP{i:03d}',
                    'grade': grade,
                    'designation': designation,
                    'location': location,
                    'employment_type': emp_type1,
                    'job_start_date': job_start,
                    'status': 'ACTIVE',
                    'supervisor': supervisor
                }
            )
            employees.append(emp)
            self.stdout.write(self.style.SUCCESS(f"[OK] Created Employee: {emp.employee_id} - {emp_user.full_name}"))

        # 8. Create Leave Types
        self.stdout.write("\n8. Creating Leave Types...")
        
        annual_leave, _ = LeaveType.objects.get_or_create(
            code='LV-ANNUAL',
            defaults={
                'name': 'Annual Leave',
                'max_days_per_year': 20,
                'is_paid': True,
                'is_active': True
            }
        )

        sick_leave, _ = LeaveType.objects.get_or_create(
            code='LV-SICK',
            defaults={
                'name': 'Sick Leave',
                'max_days_per_year': 14,
                'is_paid': True,
                'is_active': True
            }
        )

        for emp in employees:
            LeaveBalance.objects.get_or_create(
                employee=emp,
                leave_type=annual_leave,
                year=date.today().year,
                defaults={
                    'allocated': 20,
                    'used': 0,
                    'balance': 20
                }
            )
            LeaveBalance.objects.get_or_create(
                employee=emp,
                leave_type=sick_leave,
                year=date.today().year,
                defaults={
                    'allocated': 14,
                    'used': 0,
                    'balance': 14
                }
            )

        self.stdout.write(self.style.SUCCESS("[OK] Created Leave Types and Balances"))

        self.stdout.write("\n" + "=" * 50)
        self.stdout.write(self.style.SUCCESS("Demo Data Creation Complete!"))
        self.stdout.write("=" * 50)
        self.stdout.write("\nLogin Credentials:")
        self.stdout.write("Admin: admin@payroll.com / admin123")
        self.stdout.write("Supervisor 1: supervisor1@payroll.com / super123")
        self.stdout.write("Supervisor 2: supervisor2@payroll.com / super123")
        self.stdout.write("Employees: employee1@payroll.com to employee5@payroll.com / emp123")
