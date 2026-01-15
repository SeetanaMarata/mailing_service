from django.contrib.auth.models import Group, Permission
from django.contrib.contenttypes.models import ContentType
from django.core.management.base import BaseCommand

from clients.models import Client
from mailings.models import Mailing
from mailmessages.models import Message


class Command(BaseCommand):
    help = "Создает группу менеджеров с необходимыми правами"

    def handle(self, *args, **options):
        # Создаем группу менеджеров
        managers_group, created = Group.objects.get_or_create(name="Менеджеры")

        if created:
            self.stdout.write(self.style.SUCCESS('Группа "Менеджеры" создана'))

            # Получаем права на просмотр
            view_permissions = Permission.objects.filter(codename__startswith="view_")

            # Добавляем права на просмотр всех моделей
            for perm in view_permissions:
                managers_group.permissions.add(perm)

            self.stdout.write(self.style.SUCCESS('Права добавлены группе "Менеджеры"'))
        else:
            self.stdout.write(self.style.WARNING('Группа "Менеджеры" уже существует'))
