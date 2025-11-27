from rest_framework.permissions import BasePermission, SAFE_METHODS

class IsAdminOrReadOnly(BasePermission):
    """
    - GET / HEAD / OPTIONS = autorisé à tout le monde
    - POST / PUT / DELETE = seulement admin
    """
    def has_permission(self, request, view):
        if request.method in SAFE_METHODS:
            return True  # lecture OK pour tous
        return request.user.is_staff  # écriture = admin seulement
