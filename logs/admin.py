from django.contrib import admin

from .models import MailingLog


@admin.register(MailingLog)
class MailingLogAdmin(admin.ModelAdmin):
    list_display = ("id", "mailing", "client", "status", "attempt_time")
    list_filter = ("status", "attempt_time")
    readonly_fields = ("attempt_time",)
