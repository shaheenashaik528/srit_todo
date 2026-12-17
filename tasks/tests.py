from django.test import TestCase
from django.urls import reverse

from .models import Task


class TaskPageTests(TestCase):
    def test_list_page_renders_tasks_and_summary(self):
        Task.objects.create(title="Write tests")
        Task.objects.create(title="Review results", completed=True)

        response = self.client.get(reverse("task_list"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Write tests")
        self.assertContains(response, "Review results")
        self.assertEqual(response.context["active_count"], 1)
        self.assertEqual(response.context["completed_count"], 1)

    def test_create_update_toggle_and_delete(self):
        response = self.client.post(
            reverse("create_task"),
            {"title": "  Draft plan  ", "description": "First version"},
        )
        self.assertRedirects(response, reverse("task_list"))
        task = Task.objects.get()
        self.assertEqual(task.title, "Draft plan")

        response = self.client.post(
            reverse("update_task", args=[task.pk]),
            {"title": "Final plan", "description": "Updated note"},
        )
        self.assertRedirects(response, reverse("task_list"))
        task.refresh_from_db()
        self.assertEqual(task.title, "Final plan")
        self.assertEqual(task.description, "Updated note")

        self.client.post(reverse("toggle_task", args=[task.pk]))
        task.refresh_from_db()
        self.assertTrue(task.completed)

        response = self.client.post(reverse("delete_task", args=[task.pk]))
        self.assertRedirects(response, reverse("task_list"))
        self.assertFalse(Task.objects.exists())

    def test_create_rejects_empty_title(self):
        self.client.post(reverse("create_task"), {"title": "   "})

        self.assertFalse(Task.objects.exists())
