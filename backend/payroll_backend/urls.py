"""
URL configuration for payroll_backend project.
"""
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/v1/auth/', include('apps.users.urls')),
    path('api/v1/master-data/', include('apps.master_data.urls')),
    path('api/v1/employees/', include('apps.employees.urls')),
    path('api/v1/payroll/', include('apps.payroll.urls')),
]
