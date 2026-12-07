from django.urls import path

from . import views

app_name = "core"

urlpatterns = [
    path("", views.home, name="home"),
    path("about/", views.about, name="about"),
    path("expertise/", views.expertise, name="expertise"),
    path("experience/", views.experience, name="experience"),
    path("resume/", views.resume, name="resume"),
    path("dashboard/", views.dashboard, name="dashboard"),
]