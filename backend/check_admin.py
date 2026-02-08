import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'payroll_backend.settings')
django.setup()

from apps.users.models import User

admin = User.objects.filter(email='admin@payroll.com').first()
if admin:
    print(f"Admin exists: Yes")
    print(f"Email: {admin.email}")
    print(f"Role: {admin.role}")
    print(f"Is Active: {admin.is_active}")
    print(f"Password check: {admin.check_password('admin123')}")
    print(f"Has usable password: {admin.has_usable_password()}")
else:
    print("Admin user not found!")
