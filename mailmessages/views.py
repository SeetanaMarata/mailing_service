from django.contrib import messages as django_messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from .forms import MessageForm
from .models import Message


@login_required
def message_list(request):
    """Список сообщений текущего пользователя"""
    if request.user.has_perm("mailmessages.can_view_all_messages"):
        # Менеджер видит все сообщения
        messages = Message.objects.all()
    else:
        # Обычный пользователь видит только свои
        messages = Message.objects.filter(owner=request.user)
    return render(request, "mailmessages/message_list.html", {"messages": messages})


@login_required
def message_create(request):
    """Создание нового сообщения"""
    if request.method == "POST":
        form = MessageForm(request.POST)
        if form.is_valid():
            message = form.save(commit=False)
            message.owner = request.user
            message.save()
            django_messages.success(request, "Сообщение успешно создано!")
            return redirect("mailmessages:list")
    else:
        form = MessageForm()

    return render(request, "mailmessages/message_form.html", {"form": form})


@login_required
def message_update(request, pk):
    """Редактирование сообщения"""
    message = get_object_or_404(Message, pk=pk, owner=request.user)

    if request.method == "POST":
        form = MessageForm(request.POST, instance=message)
        if form.is_valid():
            form.save()
            django_messages.success(request, "Сообщение успешно обновлено!")
            return redirect("mailmessages:list")
    else:
        form = MessageForm(instance=message)

    return render(request, "mailmessages/message_form.html", {"form": form})


@login_required
def message_delete(request, pk):
    """Удаление сообщения"""
    message = get_object_or_404(Message, pk=pk, owner=request.user)

    if request.method == "POST":
        message.delete()
        django_messages.success(request, "Сообщение успешно удалено!")
        return redirect("mailmessages:list")

    return render(
        request, "mailmessages/message_confirm_delete.html", {"message": message}
    )
