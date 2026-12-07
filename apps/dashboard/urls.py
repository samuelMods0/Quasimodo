from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="dashboard"),
    path("active-schedule/", views.active_schedule, name="active-schedule"),
]
