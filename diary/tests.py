from django.test import TestCase
from django.urls import reverse

from .models import DiaryEntry


class DiaryEntryViewsTests(TestCase):
    def test_list_renders_entries_and_search_filters(self):
        DiaryEntry.objects.create(title="A quiet morning", body="Coffee and reading")
        DiaryEntry.objects.create(title="A busy afternoon", body="Finished a project")

        response = self.client.get(reverse("diary:entry_list"), {"q": "coffee"})

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "A quiet morning")
        self.assertNotContains(response, "A busy afternoon")

    def test_create_update_and_delete_entry(self):
        response = self.client.post(
            reverse("diary:create_entry"),
            {
                "title": "  A new page  ",
                "body": "  Today I started journaling.  ",
                "mood": DiaryEntry.Mood.GRATEFUL,
                "entry_date": "2026-12-15",
            },
        )
        self.assertRedirects(response, reverse("diary:entry_list"))
        entry = DiaryEntry.objects.get()
        self.assertEqual(entry.title, "A new page")
        self.assertEqual(entry.body, "Today I started journaling.")

        response = self.client.post(
            reverse("diary:update_entry", args=[entry.pk]),
            {
                "title": "An edited page",
                "body": "Updated reflection",
                "mood": DiaryEntry.Mood.CALM,
                "entry_date": "2026-12-16",
            },
        )
        self.assertRedirects(response, reverse("diary:entry_list"))
        entry.refresh_from_db()
        self.assertEqual(entry.title, "An edited page")
        self.assertEqual(entry.mood, DiaryEntry.Mood.CALM)

        response = self.client.post(reverse("diary:delete_entry", args=[entry.pk]))
        self.assertRedirects(response, reverse("diary:entry_list"))
        self.assertFalse(DiaryEntry.objects.exists())

    def test_create_requires_title_and_body(self):
        self.client.post(
            reverse("diary:create_entry"),
            {"title": " ", "body": "", "mood": DiaryEntry.Mood.CALM, "entry_date": "2026-12-15"},
        )

        self.assertFalse(DiaryEntry.objects.exists())
