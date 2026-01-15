from django.contrib import messages as django_messages
from django.contrib.auth.decorators import login_required
from django.core.cache import cache
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from clients.models import Client

from .forms import MailingForm
from .models import Mailing


@login_required
def home(request):
    """Главная страница со статистикой"""
    # Ключ кеша уникален для каждого пользователя
    cache_key = f"stats_{request.user.id}"
    stats = cache.get(cache_key)

    if not stats:
        # Обновляем статусы перед подсчетом
        if request.user.has_perm("mailings.can_view_all_mailings"):
            mailings = Mailing.objects.all()
        else:
            mailings = Mailing.objects.filter(owner=request.user)

        for mailing in mailings:
            mailing.update_status()

        # Для менеджера - статистика по всей системе
        if request.user.has_perm("mailings.can_view_all_mailings"):
            total_mailings = Mailing.objects.all().count()
            active_mailings = Mailing.objects.filter(status="started").count()
            unique_clients = Client.objects.values("email").distinct().count()
        else:
            # Для обычного пользователя - только его статистика
            total_mailings = Mailing.objects.filter(owner=request.user).count()
            active_mailings = Mailing.objects.filter(
                owner=request.user, status="started"
            ).count()
            unique_clients = (
                Client.objects.filter(owner=request.user)
                .values("email")
                .distinct()
                .count()
            )

        stats = {
            "total_mailings": total_mailings,
            "active_mailings": active_mailings,
            "unique_clients": unique_clients,
        }
        # Кешируем на 5 минут
        cache.set(cache_key, stats, 300)

    return render(request, "mailings/index.html", stats)


@login_required
def mailing_list(request):
    """Список рассылок пользователя"""
    if request.user.has_perm("mailings.can_view_all_mailings"):
        # Менеджер видит все рассылки
        mailings = Mailing.objects.all()
    else:
        # Обычный пользователь видит только свои
        mailings = Mailing.objects.filter(owner=request.user)

    # Обновляем статусы всех рассылок
    for mailing in mailings:
        mailing.update_status()

    return render(request, "mailings/mailing_list.html", {"mailings": mailings})


@login_required
def mailing_create(request):
    """Создание новой рассылки"""
    if request.method == "POST":
        form = MailingForm(data=request.POST, user=request.user)
        if form.is_valid():
            mailing = form.save(commit=False)
            mailing.owner = request.user
            mailing.save()
            form.save_m2m()
            django_messages.success(request, "Рассылка успешно создана!")
            return redirect("mailings:list")
    else:
        form = MailingForm(user=request.user)

    return render(request, "mailings/mailing_form.html", {"form": form})


@login_required
def mailing_update(request, pk):
    """Редактирование рассылки"""
    mailing = get_object_or_404(Mailing, pk=pk, owner=request.user)

    if request.method == "POST":
        form = MailingForm(data=request.POST, instance=mailing, user=request.user)
        if form.is_valid():
            form.save()
            django_messages.success(request, "Рассылка успешно обновлена!")
            return redirect("mailings:list")
    else:
        form = MailingForm(instance=mailing, user=request.user)

    return render(request, "mailings/mailing_form.html", {"form": form})


@login_required
def mailing_delete(request, pk):
    """Удаление рассылки"""
    mailing = get_object_or_404(Mailing, pk=pk, owner=request.user)

    if request.method == "POST":
        mailing.delete()
        django_messages.success(request, "Рассылка успешно удалена!")
        return redirect("mailings:list")

    return render(request, "mailings/mailing_confirm_delete.html", {"mailing": mailing})


@login_required
def mailing_send(request, pk):
    """Ручная отправка рассылки"""
    mailing = get_object_or_404(Mailing, pk=pk, owner=request.user)

    if request.method == "POST":
        # Проверяем, можно ли отправлять
        now = timezone.now()  # ← эта строка требует импорт timezone
        if (
            mailing.start_time <= now <= mailing.end_time
            and mailing.status == "started"
        ):
            # Запускаем отправку
            from django.core.management import call_command

            try:
                call_command("send_mailings")
                django_messages.success(request, "Рассылка успешно отправлена!")
            except Exception as e:
                django_messages.error(request, f"Ошибка при отправке: {e}")
        else:
            django_messages.error(
                request, "Рассылка не может быть отправлена. Проверьте время и статус."
            )

        return redirect("mailings:list")

    return render(request, "mailings/mailing_send_confirm.html", {"mailing": mailing})
