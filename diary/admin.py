from django.contrib import admin

from .models import DiaryEntry


@admin.register(DiaryEntry)
class DiaryEntryAdmin(admin.ModelAdmin):
    list_display = ("title", "entry_date", "mood", "updated_at")
    list_filter = ("mood", "entry_date")
    search_fields = ("title", "body")
    ordering = ("-entry_date", "-created_at")
