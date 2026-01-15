from django.conf import settings
from django.contrib.auth import get_user_model
from django.core.mail import send_mail
from django.core.management.base import BaseCommand
from django.utils import timezone

from logs.models import MailingLog
from mailings.models import Mailing

User = get_user_model()


class Command(BaseCommand):
    help = "Отправляет активные рассылки"

    def handle(self, *args, **kwargs):
        now = timezone.now()

        # Находим рассылки, которые нужно отправить
        mailings = Mailing.objects.filter(
            status="started", start_time__lte=now, end_time__gte=now
        )

        self.stdout.write(f"Найдено активных рассылок: {mailings.count()}")

        for mailing in mailings:
            self.send_mailing(mailing)

    def send_mailing(self, mailing):
        """Отправляет рассылку всем клиентам"""
        self.stdout.write(f"Отправка рассылки #{mailing.id}...")

        for client in mailing.clients.all():
            try:
                # Отправляем письмо
                send_mail(
                    subject=mailing.message.subject,
                    message=mailing.message.body,
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    recipient_list=[client.email],
                    fail_silently=False,
                )

                # Логируем успешную отправку
                MailingLog.objects.create(
                    mailing=mailing,
                    client=client,
                    status="success",
                    server_response="Письмо успешно отправлено",
                )

                self.stdout.write(
                    self.style.SUCCESS(f"✓ Письмо отправлено клиенту {client.email}")
                )

            except Exception as e:
                # Логируем ошибку
                MailingLog.objects.create(
                    mailing=mailing,
                    client=client,
                    status="failed",
                    server_response=str(e)[:500],  # Ограничиваем длину
                )

                self.stdout.write(
                    self.style.ERROR(
                        f"✗ Ошибка при отправке клиенту {client.email}: {str(e)[:100]}"
                    )
                )

        self.stdout.write(self.style.SUCCESS(f"Рассылка #{mailing.id} завершена"))
