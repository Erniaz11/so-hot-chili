from rest_framework import permissions

class IsOwner(permissions.BasePermission):
    """
    Проверка, что объект принадлежит текущему пользователю.
    """
    def has_object_permission(self, request, view, obj):
        if hasattr(obj, 'owner'):
            return obj.owner == request.user
        if hasattr(obj, 'task_list'):
            return obj.task_list.owner == request.user
        return False