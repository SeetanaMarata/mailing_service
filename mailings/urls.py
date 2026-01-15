from django.urls import path

from . import views

app_name = "mailings"

urlpatterns = [
    path("", views.home, name="home"),
    path("mailings/", views.mailing_list, name="list"),
    path("mailings/create/", views.mailing_create, name="create"),
    path("mailings/<int:pk>/edit/", views.mailing_update, name="update"),
    path("mailings/<int:pk>/delete/", views.mailing_delete, name="delete"),
    path("mailings/<int:pk>/send/", views.mailing_send, name="send"),
]
