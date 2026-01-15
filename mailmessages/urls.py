from django.urls import path

from . import views

app_name = "mailmessages"

urlpatterns = [
    path("", views.message_list, name="list"),
    path("create/", views.message_create, name="create"),
    path("<int:pk>/edit/", views.message_update, name="update"),
    path("<int:pk>/delete/", views.message_delete, name="delete"),
]
