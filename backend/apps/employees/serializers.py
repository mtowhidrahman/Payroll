from rest_framework import serializers
from .models import Employee
from apps.users.serializers import UserSerializer
from apps.master_data.serializers import GradeSerializer, DesignationSerializer, LocationSerializer, EmploymentTypeSerializer


class EmployeeSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    user_id = serializers.IntegerField(write_only=True, required=False)
    grade_name = serializers.CharField(source='grade.name', read_only=True)
    designation_name = serializers.CharField(source='designation.name', read_only=True)
    location_name = serializers.CharField(source='location.name', read_only=True)
    employment_type_name = serializers.CharField(source='employment_type.name', read_only=True)
    supervisor_name = serializers.CharField(source='supervisor.full_name', read_only=True)
    job_length_years = serializers.ReadOnlyField()

    class Meta:
        model = Employee
        fields = [
            'id', 'user', 'user_id', 'employee_id', 'grade', 'grade_name',
            'designation', 'designation_name', 'location', 'location_name',
            'employment_type', 'employment_type_name', 'job_start_date',
            'status', 'supervisor', 'supervisor_name', 'job_length_years',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at', 'job_length_years']


class EmployeeListSerializer(serializers.ModelSerializer):
    user_name = serializers.CharField(source='user.full_name', read_only=True)
    user_email = serializers.CharField(source='user.email', read_only=True)
    grade_name = serializers.CharField(source='grade.name', read_only=True)
    designation_name = serializers.CharField(source='designation.name', read_only=True)

    class Meta:
        model = Employee
        fields = [
            'id', 'employee_id', 'user_name', 'user_email',
            'grade_name', 'designation_name', 'status', 'job_start_date'
        ]
