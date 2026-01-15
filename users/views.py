from django.contrib import messages as django_messages
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

from .forms import UserLoginForm, UserRegisterForm
from .models import User


def register(request):
    """Регистрация нового пользователя"""
    if request.method == "POST":
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            django_messages.success(request, "Регистрация прошла успешно!")
            return redirect("mailings:home")
    else:
        form = UserRegisterForm()

    return render(request, "users/register.html", {"form": form})


def user_login(request):
    """Вход пользователя"""
    if request.method == "POST":
        form = UserLoginForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data["email"]
            password = form.cleaned_data["password"]

            # Используем наш бэкенд
            from .backends import EmailBackend

            backend = EmailBackend()
            user = backend.authenticate(request, email=email, password=password)

            if user is not None:
                # Указываем бэкенд при входе
                login(request, user, backend="users.backends.EmailBackend")
                django_messages.success(request, "Вход выполнен успешно!")
                return redirect("mailings:home")
            else:
                django_messages.error(request, "Неверный email или пароль")
    else:
        form = UserLoginForm()

    return render(request, "users/login.html", {"form": form})


@login_required
def user_logout(request):
    """Выход пользователя"""
    logout(request)
    django_messages.success(request, "Вы успешно вышли из системы")
    return redirect("mailings:home")


@login_required
def profile(request):
    """Профиль пользователя"""
    return render(request, "users/profile.html", {"user": request.user})
