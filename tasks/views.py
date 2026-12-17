from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_GET, require_POST

from .models import Task


@require_GET
def task_list(request):
    tasks = Task.objects.order_by("-created_at")
    return render(
        request,
        "tasks/task_list.html",
        {
            "tasks": tasks,
            "completed_count": tasks.filter(completed=True).count(),
            "active_count": tasks.filter(completed=False).count(),
        },
    )


@require_POST
def create_task(request):
    title = request.POST.get("title", "").strip()
    if not title:
        messages.error(request, "Add a task title before saving.")
        return redirect("task_list")

    Task.objects.create(
        title=title,
        description=request.POST.get("description", "").strip(),
    )
    messages.success(request, "Task added.")
    return redirect("task_list")


@require_POST
def update_task(request, pk):
    task = get_object_or_404(Task, pk=pk)
    title = request.POST.get("title", "").strip()
    if not title:
        messages.error(request, "A task title cannot be empty.")
        return redirect("task_list")

    task.title = title
    task.description = request.POST.get("description", "").strip()
    task.save(update_fields=["title", "description"])
    messages.success(request, "Task updated.")
    return redirect("task_list")


@require_POST
def toggle_task(request, pk):
    task = get_object_or_404(Task, pk=pk)
    task.completed = not task.completed
    task.save(update_fields=["completed"])
    return redirect("task_list")


@require_POST
def delete_task(request, pk):
    task = get_object_or_404(Task, pk=pk)
    task.delete()
    messages.success(request, "Task deleted.")
    return redirect("task_list")
