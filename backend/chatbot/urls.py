
from django.urls import path
from . import views


urlpatterns = [
    path("messages/", views.messages, name="messages"),
    path("csrf/", views.csrf_token, name="csrf_token"),
    path("categories/", views.categories, name="categories"),
    path("feedback/", views.feedback, name="feedback"),
]
