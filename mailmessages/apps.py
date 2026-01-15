from django.apps import AppConfig


class MailmessagesConfig(AppConfig):  # Исправленное название
    default_auto_field = "django.db.models.BigAutoField"
    name = "mailmessages"  # Исправлено!
    verbose_name = "Сообщения"
