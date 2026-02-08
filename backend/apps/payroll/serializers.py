from rest_framework import serializers
from .models import (
    AllowanceType, DeductionType, SalaryStructure,
    SalaryAllowance, SalaryDeduction, PayrollRun, PayrollEntry
)
from apps.employees.serializers import EmployeeListSerializer


class AllowanceTypeSerializer(serializers.ModelSerializer):
    class Meta:
        model = AllowanceType
        fields = ['id', 'name', 'code', 'description', 'is_active', 'created_at']
        read_only_fields = ['id', 'created_at']


class DeductionTypeSerializer(serializers.ModelSerializer):
    class Meta:
        model = DeductionType
        fields = ['id', 'name', 'code', 'description', 'is_active', 'created_at']
        read_only_fields = ['id', 'created_at']


class SalaryAllowanceSerializer(serializers.ModelSerializer):
    allowance_type_name = serializers.CharField(source='allowance_type.name', read_only=True)

    class Meta:
        model = SalaryAllowance
        fields = ['id', 'allowance_type', 'allowance_type_name', 'amount', 'percentage', 'is_active']
        read_only_fields = ['id']


class SalaryDeductionSerializer(serializers.ModelSerializer):
    deduction_type_name = serializers.CharField(source='deduction_type.name', read_only=True)

    class Meta:
        model = SalaryDeduction
        fields = ['id', 'deduction_type', 'deduction_type_name', 'amount', 'percentage', 'is_active']
        read_only_fields = ['id']


class SalaryStructureSerializer(serializers.ModelSerializer):
    grade_name = serializers.CharField(source='grade.name', read_only=True)
    allowances = SalaryAllowanceSerializer(many=True, read_only=True)
    deductions = SalaryDeductionSerializer(many=True, read_only=True)

    class Meta:
        model = SalaryStructure
        fields = [
            'id', 'grade', 'grade_name', 'basic_salary', 'is_active',
            'effective_from', 'effective_to', 'allowances', 'deductions',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']


class PayrollEntrySerializer(serializers.ModelSerializer):
    employee = EmployeeListSerializer(read_only=True)
    employee_id = serializers.IntegerField(write_only=True, required=False)

    class Meta:
        model = PayrollEntry
        fields = [
            'id', 'payroll_run', 'employee', 'employee_id',
            'basic_salary', 'total_allowances', 'gross_salary',
            'tax_amount', 'pf_employee', 'pf_employer', 'gratuity',
            'loan_installment', 'leave_deduction', 'total_deductions',
            'net_payable', 'days_present', 'days_absent', 'days_leave',
            'created_at', 'updated_at'
        ]
        read_only_fields = [
            'id', 'created_at', 'updated_at',
            'basic_salary', 'total_allowances', 'gross_salary',
            'tax_amount', 'pf_employee', 'pf_employer', 'gratuity',
            'loan_installment', 'leave_deduction', 'total_deductions',
            'net_payable', 'days_present', 'days_absent', 'days_leave'
        ]


class PayrollRunSerializer(serializers.ModelSerializer):
    created_by_name = serializers.CharField(source='created_by.full_name', read_only=True)
    approved_by_name = serializers.CharField(source='approved_by.full_name', read_only=True)
    entries = PayrollEntrySerializer(many=True, read_only=True)
    total_employees = serializers.SerializerMethodField()
    total_amount = serializers.SerializerMethodField()

    class Meta:
        model = PayrollRun
        fields = [
            'id', 'month', 'year', 'status', 'created_by', 'created_by_name',
            'approved_by', 'approved_by_name', 'approved_at', 'locked_at',
            'entries', 'total_employees', 'total_amount',
            'created_at', 'updated_at'
        ]
        read_only_fields = [
            'id', 'created_at', 'updated_at', 'approved_at', 'locked_at',
            'created_by_name', 'approved_by_name'
        ]

    def get_total_employees(self, obj):
        return obj.entries.count()

    def get_total_amount(self, obj):
        return sum(entry.net_payable for entry in obj.entries.all())
