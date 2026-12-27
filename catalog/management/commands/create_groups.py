from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group, Permission
from django.contrib.contenttypes.models import ContentType

from catalog.models import Product


class Command(BaseCommand):
    help = 'Создаёт группу «Модератор продуктов» с нужными правами'

    def handle(self, *args, **options):
        group, created = Group.objects.get_or_create(name='Модератор продуктов')

        content_type = ContentType.objects.get_for_model(Product)


        can_unpublish = Permission.objects.get(
            content_type=content_type,
            codename='can_unpublish_product',
        )


        can_delete = Permission.objects.get(
            content_type=content_type,
            codename='delete_product',
        )

        group.permissions.add(can_unpublish, can_delete)
        group.save()

        if created:
            self.stdout.write(self.style.SUCCESS(
                f'Группа «{group.name}» создана с правами: '
                f'{can_unpublish.codename}, {can_delete.codename}'
            ))
        else:
            self.stdout.write(self.style.WARNING(
                f'Группа «{group.name}» уже существует — права обновлены'
            ))