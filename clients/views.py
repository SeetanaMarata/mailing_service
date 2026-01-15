from django.contrib import messages as django_messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from .forms import ClientForm
from .models import Client


@login_required
def client_list(request):
    """Список клиентов"""
    if request.user.has_perm("clients.can_view_all_clients"):
        # Менеджер видит всех клиентов
        clients = Client.objects.all()
    else:
        # Обычный пользователь видит только своих
        clients = Client.objects.filter(owner=request.user)
    return render(request, "clients/client_list.html", {"clients": clients})


@login_required
def client_create(request):
    """Создание нового клиента"""
    if request.method == "POST":
        form = ClientForm(request.POST)
        if form.is_valid():
            client = form.save(commit=False)
            client.owner = request.user
            client.save()
            django_messages.success(request, "Клиент успешно создан!")
            return redirect("clients:list")
    else:
        form = ClientForm()

    return render(request, "clients/client_form.html", {"form": form})


@login_required
def client_update(request, pk):
    """Редактирование клиента"""
    client = get_object_or_404(Client, pk=pk, owner=request.user)

    if request.method == "POST":
        form = ClientForm(request.POST, instance=client)
        if form.is_valid():
            form.save()
            django_messages.success(request, "Клиент успешно обновлен!")
            return redirect("clients:list")
    else:
        form = ClientForm(instance=client)

    return render(request, "clients/client_form.html", {"form": form})


@login_required
def client_delete(request, pk):
    """Удаление клиента"""
    client = get_object_or_404(Client, pk=pk, owner=request.user)

    if request.method == "POST":
        client.delete()
        django_messages.success(request, "Клиент успешно удален!")
        return redirect("clients:list")

    return render(request, "clients/client_confirm_delete.html", {"client": client})
