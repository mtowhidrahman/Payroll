from rest_framework import permissions


class IsAdminOrReadOnly(permissions.BasePermission):
    """Only ADMIN can create/update/delete, others read-only"""
    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return request.user.is_authenticated
        return request.user.is_authenticated and request.user.role == 'ADMIN'


class IsSupervisorOrAdmin(permissions.BasePermission):
    """SUPERVISOR and ADMIN can approve"""
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.role in ['ADMIN', 'SUPERVISOR']


class IsEmployeeOrSupervisor(permissions.BasePermission):
    """Employee can view own, Supervisor can view assigned"""
    def has_permission(self, request, view):
        return request.user.is_authenticated
    
    def has_object_permission(self, request, view, obj):
        if request.user.role == 'ADMIN':
            return True
        if request.user.role == 'SUPERVISOR':
            # Supervisor can view their subordinates
            if hasattr(obj, 'employee'):
                return obj.employee.supervisor == request.user
            return False
        if request.user.role == 'EMPLOYEE':
            # Employee can view own
            if hasattr(obj, 'employee'):
                return obj.employee.user == request.user
            return False
        return False
