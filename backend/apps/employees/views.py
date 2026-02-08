from rest_framework import viewsets, filters
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Employee
from .serializers import EmployeeSerializer, EmployeeListSerializer
from apps.master_data.permissions import IsAdminOrReadOnly


class EmployeeViewSet(viewsets.ModelViewSet):
    queryset = Employee.objects.select_related(
        'user', 'grade', 'designation', 'location', 'employment_type', 'supervisor'
    ).all()
    serializer_class = EmployeeSerializer
    permission_classes = [IsAdminOrReadOnly]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['status', 'grade', 'designation', 'location', 'employment_type', 'supervisor']
    search_fields = ['employee_id', 'user__full_name', 'user__email']
    ordering_fields = ['employee_id', 'job_start_date', 'created_at']
    ordering = ['employee_id']

    def get_serializer_class(self):
        if self.action == 'list':
            return EmployeeListSerializer
        return EmployeeSerializer

    @action(detail=False, methods=['get'])
    def my_profile(self, request):
        """Get current user's employee profile"""
        try:
            employee = Employee.objects.get(user=request.user)
            serializer = self.get_serializer(employee)
            return Response(serializer.data)
        except Employee.DoesNotExist:
            return Response({'detail': 'Employee profile not found'}, status=404)

    @action(detail=False, methods=['get'], permission_classes=[IsAdminOrReadOnly])
    def subordinates(self, request):
        """Get subordinates for supervisor"""
        if request.user.role != 'SUPERVISOR':
            return Response({'detail': 'Only supervisors can view subordinates'}, status=403)
        
        subordinates = Employee.objects.filter(supervisor=request.user)
        serializer = EmployeeListSerializer(subordinates, many=True)
        return Response(serializer.data)
