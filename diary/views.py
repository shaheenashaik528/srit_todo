from django.contrib import messages
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views.decorators.http import require_GET, require_POST

from .forms import DiaryEntryForm
from .models import DiaryEntry


@require_GET
def entry_list(request):
    entries = DiaryEntry.objects.all()
    query = request.GET.get("q", "").strip()
    mood = request.GET.get("mood", "")

    if query:
        entries = entries.filter(Q(title__icontains=query) | Q(body__icontains=query))
    if mood in DiaryEntry.Mood.values:
        entries = entries.filter(mood=mood)

    form = DiaryEntryForm(initial={"entry_date": timezone.localdate()})
    return render(
        request,
        "diary/entry_list.html",
        {
            "entries": entries,
            "form": form,
            "query": query,
            "selected_mood": mood,
            "moods": DiaryEntry.Mood.choices,
            "entry_count": DiaryEntry.objects.count(),
            "today": timezone.localdate(),
        },
    )


@require_POST
def create_entry(request):
    form = DiaryEntryForm(request.POST)
    if form.is_valid():
        form.save()
        messages.success(request, "Your entry has been saved.")
    else:
        messages.error(request, "Please check the entry details and try again.")
    return redirect("diary:entry_list")


@require_POST
def update_entry(request, pk):
    entry = get_object_or_404(DiaryEntry, pk=pk)
    form = DiaryEntryForm(request.POST, instance=entry)
    if form.is_valid():
        form.save()
        messages.success(request, "Your entry has been updated.")
    else:
        messages.error(request, "Please check the entry details and try again.")
    return redirect("diary:entry_list")


@require_POST
def delete_entry(request, pk):
    entry = get_object_or_404(DiaryEntry, pk=pk)
    entry.delete()
    messages.success(request, "Entry deleted.")
    return redirect("diary:entry_list")
