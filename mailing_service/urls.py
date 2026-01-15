from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("mailings.urls", namespace="mailings")),
    path("clients/", include("clients.urls", namespace="clients")),
    path("messages/", include("mailmessages.urls", namespace="mailmessages")),
    path("users/", include("users.urls", namespace="users")),  # Добавили
]
