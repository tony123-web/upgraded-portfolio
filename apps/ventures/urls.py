from django.urls import path
from . import views

app_name = "ventures"

urlpatterns = [
    path("", views.venture_list, name="list"),
    path("<slug:slug>/", views.venture_detail, name="detail"),
]