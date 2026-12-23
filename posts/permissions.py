from rest_framework import permissions


class IsOwner(permissions.BasePermission):
    """Only the post's author may view or change it."""
    def has_object_permission(self, request, view, obj):
        return obj.author == request.user
