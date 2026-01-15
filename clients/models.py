from django.contrib.auth import get_user_model
from django.db import models

User = get_user_model()


class Client(models.Model):
    email = models.EmailField(verbose_name="Email")
    full_name = models.CharField(max_length=255, verbose_name="Ф.И.О.")
    comment = models.TextField(verbose_name="Комментарий", blank=True)
    owner = models.ForeignKey(
        User, on_delete=models.CASCADE, verbose_name="Владелец", related_name="clients"
    )
    created_at = models.DateTimeField(  # ДОБАВЬ ЭТУ СТРОЧКУ
        auto_now_add=True, verbose_name="Дата создания"
    )

    class Meta:
        verbose_name = "Клиент"
        verbose_name_plural = "Клиенты"
        ordering = ["-created_at"]  # Теперь будет работать
        permissions = [
            ("can_view_all_clients", "Может просматривать всех клиентов"),
        ]

    def __str__(self):
        return f"{self.full_name} ({self.email})"
