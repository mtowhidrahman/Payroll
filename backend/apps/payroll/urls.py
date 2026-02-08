from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    AllowanceTypeViewSet, DeductionTypeViewSet,
    SalaryStructureViewSet, PayrollRunViewSet, PayrollEntryViewSet
)

router = DefaultRouter()
router.register(r'allowance-types', AllowanceTypeViewSet, basename='allowance-type')
router.register(r'deduction-types', DeductionTypeViewSet, basename='deduction-type')
router.register(r'salary-structures', SalaryStructureViewSet, basename='salary-structure')
router.register(r'payroll-runs', PayrollRunViewSet, basename='payroll-run')
router.register(r'payroll-entries', PayrollEntryViewSet, basename='payroll-entry')

app_name = 'payroll'

urlpatterns = [
    path('', include(router.urls)),
]
