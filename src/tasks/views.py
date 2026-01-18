from __future__ import annotations

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from audit.utils import log_event

from .forms import TaskForm
from .models import Task


def _is_admin(user) -> bool:
    return user.is_authenticated and user.groups.filter(name="Admin").exists()


@login_required
def task_list(request):
    if _is_admin(request.user):
        tasks = Task.objects.select_related("owner").order_by("-updated_at")
    else:
        tasks = Task.objects.filter(owner=request.user).order_by("-updated_at")
    return render(request, "tasks/list.html", {"tasks": tasks, "is_admin": _is_admin(request.user)})


@login_required
def task_detail(request, pk: int):
    if _is_admin(request.user):
        task = get_object_or_404(Task, pk=pk)
    else:
        task = get_object_or_404(Task, pk=pk, owner=request.user)
    return render(request, "tasks/detail.html", {"task": task, "is_admin": _is_admin(request.user)})


@login_required
def task_create(request):
    if request.method == "POST":
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.owner = request.user
            task.save()
            log_event(request, request.user, "TASK_CREATE", {"task_id": task.id})
            messages.success(request, "Task created.")
            return redirect("tasks:detail", pk=task.id)
        messages.error(request, "Please correct the errors below.")
    else:
        form = TaskForm()
    return render(request, "tasks/form.html", {"form": form, "mode": "create"})


@login_required
def task_update(request, pk: int):
    if _is_admin(request.user):
        task = get_object_or_404(Task, pk=pk)
    else:
        task = get_object_or_404(Task, pk=pk, owner=request.user)

    if request.method == "POST":
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            log_event(request, request.user, "TASK_UPDATE", {"task_id": task.id})
            messages.success(request, "Task updated.")
            return redirect("tasks:detail", pk=task.id)
        messages.error(request, "Please correct the errors below.")
    else:
        form = TaskForm(instance=task)

    return render(request, "tasks/form.html", {"form": form, "mode": "update", "task": task})


@login_required
def task_delete(request, pk: int):
    if _is_admin(request.user):
        task = get_object_or_404(Task, pk=pk)
    else:
        task = get_object_or_404(Task, pk=pk, owner=request.user)

    if request.method == "POST":
        task_id = task.id
        task.delete()
        log_event(request, request.user, "TASK_DELETE", {"task_id": task_id})
        messages.success(request, "Task deleted.")
        return redirect("tasks:list")

    return render(request, "tasks/confirm_delete.html", {"task": task})
