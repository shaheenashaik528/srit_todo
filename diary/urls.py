from django.urls import path

from . import views


app_name = "diary"

urlpatterns = [
    path("", views.entry_list, name="entry_list"),
    path("create/", views.create_entry, name="create_entry"),
    path("<int:pk>/update/", views.update_entry, name="update_entry"),
    path("<int:pk>/delete/", views.delete_entry, name="delete_entry"),
]
