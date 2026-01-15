from django.contrib.auth import get_user_model
from django.db import models

User = get_user_model()


class Message(models.Model):
    subject = models.CharField(max_length=255, verbose_name="Тема письма")
    body = models.TextField(verbose_name="Тело письма")
    owner = models.ForeignKey(
        User, on_delete=models.CASCADE, verbose_name="Владелец", related_name="messages"
    )
    created_at = models.DateTimeField(  # ДОБАВЬ ЭТУ СТРОЧКУ
        auto_now_add=True, verbose_name="Дата создания"
    )

    class Meta:
        verbose_name = "Сообщение"
        verbose_name_plural = "Сообщения"
        ordering = ["-created_at"]
        permissions = [
            ("can_view_all_messages", "Может просматривать все сообщения"),
        ]

    def __str__(self):
        return self.subject
