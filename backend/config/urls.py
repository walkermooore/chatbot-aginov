
from django.contrib import admin
from django.urls import include, path

from chatbot import views as chatbot_views

urlpatterns = [
    path("", chatbot_views.home, name="home"),
    path("admin/", admin.site.urls),
    path("api/v1/", include("chatbot.urls")),
]
