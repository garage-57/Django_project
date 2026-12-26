from django.contrib.auth.mixins import LoginRequiredMixin
from django.core.exceptions import PermissionDenied


class OwnerRequiredMixin(LoginRequiredMixin):
    owner_field = 'owner'

    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return self.handle_no_permission()
        return super().dispatch(request, *args, **kwargs)

    def get_object(self, queryset=None):
        obj = super().get_object(queryset)
        owner = getattr(obj, self.owner_field)
        if owner != self.request.user and not self.request.user.is_superuser:
            raise PermissionDenied('Редактировать можно только свои товары.')
        return obj


class OwnerOrModeratorMixin(LoginRequiredMixin):
    owner_field = 'owner'
    moderator_perm = 'catalog.delete_product'

    def get_object(self, queryset=None):
        obj = super().get_object(queryset)
        user = self.request.user
        owner = getattr(obj, self.owner_field)

        is_owner = owner == user
        is_moderator = user.has_perm(self.moderator_perm)

        if not (is_owner or is_moderator or user.is_superuser):
            raise PermissionDenied('Удалять можно только свои товары или модератору.')
        return obj