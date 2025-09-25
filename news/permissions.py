from rest_framework.permissions import BasePermission, SAFE_METHODS

class NewsPermission(BasePermission):
    def has_object_permission(self, request, view, obj):
        user = request.user

        if request.method in SAFE_METHODS:
            return True

        if request.method == 'POST':
            return user.role in ['reporter','editor','admin']

        if request.method in ['PUT','PATCH']:
            if user.role in ['editor','admin']:
                return True
            return user.role == 'reporter' and obj.author == user

        if request.method == 'DELETE':
            return user.role == 'admin'

        return False
