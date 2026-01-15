from django.db import models


class MailingLog(models.Model):
    STATUS_CHOICES = [
        ("success", "Успешно"),
        ("failed", "Не успешно"),
    ]

    mailing = models.ForeignKey(
        "mailings.Mailing", on_delete=models.CASCADE, verbose_name="Рассылка"
    )
    client = models.ForeignKey(
        "clients.Client", on_delete=models.CASCADE, verbose_name="Клиент"
    )
    attempt_time = models.DateTimeField(auto_now_add=True, verbose_name="Время попытки")
    status = models.CharField(
        max_length=10, choices=STATUS_CHOICES, verbose_name="Статус"
    )
    server_response = models.TextField(verbose_name="Ответ сервера", blank=True)

    class Meta:
        verbose_name = "Лог рассылки"
        verbose_name_plural = "Логи рассылок"

    def __str__(self):
        return f"Лог #{self.id}"
