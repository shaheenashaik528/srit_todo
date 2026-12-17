from django.db import models
from django.utils import timezone


class DiaryEntry(models.Model):
    class Mood(models.TextChoices):
        HAPPY = "happy", "Happy"
        CALM = "calm", "Calm"
        GRATEFUL = "grateful", "Grateful"
        THOUGHTFUL = "thoughtful", "Thoughtful"
        TIRED = "tired", "Tired"

    title = models.CharField(max_length=180)
    body = models.TextField()
    mood = models.CharField(max_length=12, choices=Mood.choices, default=Mood.CALM)
    entry_date = models.DateField(default=timezone.localdate)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-entry_date", "-created_at"]
        verbose_name_plural = "diary entries"

    def __str__(self):
        return self.title
