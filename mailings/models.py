from django.contrib.auth import get_user_model
from django.db import models
from django.utils import timezone

User = get_user_model()


class Mailing(models.Model):
    STATUS_CHOICES = [
        ("created", "Создана"),
        ("started", "Запущена"),
        ("completed", "Завершена"),
    ]

    start_time = models.DateTimeField(verbose_name="Время начала")
    end_time = models.DateTimeField(verbose_name="Время окончания")
    status = models.CharField(
        max_length=20, choices=STATUS_CHOICES, default="created", verbose_name="Статус"
    )
    message = models.ForeignKey(
        "mailmessages.Message", on_delete=models.CASCADE, verbose_name="Сообщение"
    )
    clients = models.ManyToManyField("clients.Client", verbose_name="Получатели")
    owner = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Владелец")
    created_at = models.DateTimeField(  # ДОБАВЬ ЭТУ СТРОЧКУ (если нет)
        auto_now_add=True, verbose_name="Дата создания"
    )

    class Meta:
        verbose_name = "Рассылка"
        verbose_name_plural = "Рассылки"
        ordering = ["-created_at"]
        permissions = [
            ("can_view_all_mailings", "Может просматривать все рассылки"),
            ("can_disable_mailing", "Может отключать рассылки"),
        ]

    def __str__(self):
        return f"Рассылка #{self.id}"

    @property
    def is_active(self):
        """Проверяет, активна ли рассылка"""
        now = timezone.now()
        return self.status == "started" and self.start_time <= now <= self.end_time

    def update_status(self):
        """Обновляет статус рассылки"""
        from django.utils import timezone

        now = timezone.now()
        new_status = self.status

        if self.start_time <= now <= self.end_time:
            new_status = "started"
        elif now < self.start_time:
            new_status = "created"
        elif now > self.end_time:
            new_status = "completed"

        if new_status != self.status:
            self.status = new_status
            self.save(update_fields=["status"])
