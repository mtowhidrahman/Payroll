from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.db import transaction
from datetime import date
from .models import (
    AllowanceType, DeductionType, SalaryStructure,
    SalaryAllowance, SalaryDeduction, PayrollRun, PayrollEntry
)
from .serializers import (
    AllowanceTypeSerializer, DeductionTypeSerializer,
    SalaryStructureSerializer, PayrollRunSerializer, PayrollEntrySerializer
)
from .permissions import IsAdminOrReadOnly, IsSupervisorOrAdmin, IsEmployeeOrSupervisor
from .services.payroll_calculator import PayrollCalculator
from apps.employees.models import Employee


class AllowanceTypeViewSet(viewsets.ModelViewSet):
    queryset = AllowanceType.objects.all()
    serializer_class = AllowanceTypeSerializer
    permission_classes = [IsAdminOrReadOnly]
    filterset_fields = ['is_active']
    search_fields = ['name', 'code']


class DeductionTypeViewSet(viewsets.ModelViewSet):
    queryset = DeductionType.objects.all()
    serializer_class = DeductionTypeSerializer
    permission_classes = [IsAdminOrReadOnly]
    filterset_fields = ['is_active']
    search_fields = ['name', 'code']


class SalaryStructureViewSet(viewsets.ModelViewSet):
    queryset = SalaryStructure.objects.select_related('grade').prefetch_related('allowances', 'deductions').all()
    serializer_class = SalaryStructureSerializer
    permission_classes = [IsAdminOrReadOnly]
    filterset_fields = ['grade', 'is_active']
    search_fields = ['grade__name', 'grade__code']


class PayrollRunViewSet(viewsets.ModelViewSet):
    queryset = PayrollRun.objects.select_related('created_by', 'approved_by').prefetch_related('entries').all()
    serializer_class = PayrollRunSerializer
    permission_classes = [IsAuthenticated]
    filterset_fields = ['month', 'year', 'status']
    ordering = ['-year', '-month']

    def get_queryset(self):
        user = self.request.user
        if user.role == 'ADMIN':
            return self.queryset
        elif user.role == 'SUPERVISOR':
            # Supervisor sees payrolls for their subordinates
            employee_ids = Employee.objects.filter(supervisor=user).values_list('id', flat=True)
            return self.queryset.filter(entries__employee_id__in=employee_ids).distinct()
        else:
            # Employee sees only their own payrolls
            try:
                employee = Employee.objects.get(user=user)
                return self.queryset.filter(entries__employee=employee).distinct()
            except Employee.DoesNotExist:
                return PayrollRun.objects.none()

    @action(detail=False, methods=['post'], permission_classes=[IsAdminOrReadOnly])
    def create_run(self, request):
        """Create a new payroll run and calculate for all active employees"""
        month = request.data.get('month')
        year = request.data.get('year')

        if not month or not year:
            return Response({'error': 'Month and year are required'}, status=status.HTTP_400_BAD_REQUEST)

        # Check if payroll run already exists
        if PayrollRun.objects.filter(month=month, year=year).exists():
            return Response({'error': 'Payroll run already exists for this month/year'}, status=status.HTTP_400_BAD_REQUEST)

        with transaction.atomic():
            payroll_run = PayrollRun.objects.create(
                month=month,
                year=year,
                status='DRAFT',
                created_by=request.user
            )

            # Calculate payroll for all active employees
            employees = Employee.objects.filter(status='ACTIVE')
            for employee in employees:
                try:
                    PayrollCalculator.calculate(employee, month, year, payroll_run)
                except Exception as e:
                    # Log error but continue with other employees
                    print(f"Error calculating payroll for {employee.employee_id}: {str(e)}")

            serializer = self.get_serializer(payroll_run)
            return Response(serializer.data, status=status.HTTP_201_CREATED)

    @action(detail=True, methods=['post'], permission_classes=[IsSupervisorOrAdmin])
    def approve(self, request, pk=None):
        """Approve payroll run"""
        payroll_run = self.get_object()
        
        if payroll_run.status != 'DRAFT':
            return Response({'error': 'Only draft payrolls can be approved'}, status=status.HTTP_400_BAD_REQUEST)

        payroll_run.status = 'APPROVED'
        payroll_run.approved_by = request.user
        payroll_run.approved_at = date.today()
        payroll_run.save()

        serializer = self.get_serializer(payroll_run)
        return Response(serializer.data)

    @action(detail=True, methods=['post'], permission_classes=[IsSupervisorOrAdmin])
    def lock(self, request, pk=None):
        """Lock payroll run (finalize)"""
        payroll_run = self.get_object()
        
        if payroll_run.status != 'APPROVED':
            return Response({'error': 'Only approved payrolls can be locked'}, status=status.HTTP_400_BAD_REQUEST)

        from datetime import datetime
        payroll_run.status = 'LOCKED'
        payroll_run.locked_at = datetime.now()
        payroll_run.save()

        # Update PF balances
        from apps.pf.services import PFCalculator
        for entry in payroll_run.entries.all():
            PFCalculator.update_balance(
                entry.employee,
                entry.pf_employee,
                entry.pf_employer
            )

        serializer = self.get_serializer(payroll_run)
        return Response(serializer.data)

    @action(detail=True, methods=['post'], permission_classes=[IsAdminOrReadOnly])
    def recalculate(self, request, pk=None):
        """Recalculate payroll entries"""
        payroll_run = self.get_object()
        
        if payroll_run.status == 'LOCKED':
            return Response({'error': 'Cannot recalculate locked payroll'}, status=status.HTTP_400_BAD_REQUEST)

        with transaction.atomic():
            for entry in payroll_run.entries.all():
                PayrollCalculator.calculate(entry.employee, payroll_run.month, payroll_run.year, payroll_run)

        serializer = self.get_serializer(payroll_run)
        return Response(serializer.data)


class PayrollEntryViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = PayrollEntry.objects.select_related('employee', 'payroll_run').all()
    serializer_class = PayrollEntrySerializer
    permission_classes = [IsEmployeeOrSupervisor]
    filterset_fields = ['payroll_run', 'employee']
    ordering = ['-payroll_run__year', '-payroll_run__month']

    def get_queryset(self):
        user = self.request.user
        if user.role == 'ADMIN':
            return self.queryset
        elif user.role == 'SUPERVISOR':
            employee_ids = Employee.objects.filter(supervisor=user).values_list('id', flat=True)
            return self.queryset.filter(employee_id__in=employee_ids)
        else:
            try:
                employee = Employee.objects.get(user=user)
                return self.queryset.filter(employee=employee)
            except Employee.DoesNotExist:
                return PayrollEntry.objects.none()
