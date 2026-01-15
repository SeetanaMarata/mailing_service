from django.contrib import admin

from .models import Mailing


@admin.register(Mailing)
class MailingAdmin(admin.ModelAdmin):
    list_display = ("id", "start_time", "end_time", "status", "owner")
    list_filter = ("status", "owner")
    filter_horizontal = ("clients",)
