from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    GradeViewSet,
    DesignationViewSet,
    LocationViewSet,
    EmploymentTypeViewSet
)

router = DefaultRouter()
router.register(r'grades', GradeViewSet, basename='grade')
router.register(r'designations', DesignationViewSet, basename='designation')
router.register(r'locations', LocationViewSet, basename='location')
router.register(r'employment-types', EmploymentTypeViewSet, basename='employment-type')

app_name = 'master_data'

urlpatterns = [
    path('', include(router.urls)),
]
