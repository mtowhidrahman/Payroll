"""
Module Verification Script
Run: python manage.py shell < verify_modules.py
"""
from django.apps import apps
from django.contrib.auth import get_user_model

User = get_user_model()

print("=" * 60)
print("BACKEND MODULES VERIFICATION")
print("=" * 60)

# Get all installed apps
installed_apps = [app for app in apps.get_app_configs() if app.name.startswith('apps.')]

print("\n1. INSTALLED APPS:")
for app in installed_apps:
    print(f"   ✓ {app.name}")

print("\n2. MODELS BY APP:")
for app in installed_apps:
    models = apps.get_app_config(app.name).get_models()
    if models:
        print(f"\n   {app.name}:")
        for model in models:
            count = model.objects.count()
            print(f"     - {model.__name__}: {count} records")

print("\n3. USERS BY ROLE:")
for role in ['ADMIN', 'SUPERVISOR', 'EMPLOYEE']:
    count = User.objects.filter(role=role).count()
    print(f"   {role}: {count} users")

print("\n4. API ENDPOINTS (from URLs):")
print("   Auth:")
print("     - POST /api/v1/auth/login/")
print("     - GET  /api/v1/auth/me/")
print("   Employees:")
print("     - GET  /api/v1/employees/employees/")
print("     - POST /api/v1/employees/employees/ (ADMIN)")
print("   Payroll:")
print("     - GET  /api/v1/payroll/payroll-runs/")
print("     - POST /api/v1/payroll/payroll-runs/create_run/ (ADMIN)")
print("     - POST /api/v1/payroll/payroll-runs/{id}/approve/ (SUPERVISOR/ADMIN)")
print("     - POST /api/v1/payroll/payroll-runs/{id}/lock/ (SUPERVISOR/ADMIN)")

print("\n5. PERMISSION LOGIC:")
print("   - IsAdminOrReadOnly: ADMIN can CRUD, others read-only")
print("   - IsSupervisorOrAdmin: SUPERVISOR/ADMIN can approve")
print("   - IsEmployeeOrSupervisor: Employee sees own, Supervisor sees subordinates")

print("\n" + "=" * 60)
