from django.urls import path

from . import views

urlpatterns = [
    path("schedule-templates/", views.schedule_templates, name="schedule-templates"),
    path("week-editor/", views.week_editor, name="week-editor"),
    path("day-editor/", views.day_editor, name="day-editor"),
]
