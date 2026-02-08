from rest_framework import permissions


class IsAdminOrReadOnly(permissions.BasePermission):
    """
    Custom permission:
    - Only ADMIN can create/update/delete
    - Others (SUPERVISOR, EMPLOYEE) have read-only access
    """
    def has_permission(self, request, view):
        # Read permissions are allowed to any authenticated user
        if request.method in permissions.SAFE_METHODS:
            return request.user.is_authenticated
        
        # Write permissions are only allowed to ADMIN
        return request.user.is_authenticated and request.user.role == 'ADMIN'
