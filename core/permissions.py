from rest_framework.permissions import BasePermission, SAFE_METHODS

# Yetki sınıfını views'tan çıkarıp core/permissions.py dosyasına taşıdık. Bu sayede yetki sınıfını diğer uygulamalarda da kullanabiliriz.
# We moved the permission class from views to core/permissions.py. This way, we can use the permission class in other applications as well.
class IsOwnerOrReadOnly(BasePermission):
    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False
        if request.method in SAFE_METHODS:
            return True
        return request.user.is_staff