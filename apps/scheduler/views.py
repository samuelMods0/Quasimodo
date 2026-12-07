from django.shortcuts import render
from .models import DayTemplate, WeekTemplate, DefaultSettings, MonthAssignment

# Create your views here.

def schedule_templates(request):
    return render(request, "schedule-editor/schedule-templates.html", {
        "page_title": "Schedule Templates",
        "week_templates": WeekTemplate.objects.all(),
        "day_templates": DayTemplate.objects.all(),
    })


def week_editor(request):
    return render(request, "schedule-editor/week-editor.html", {
        "page_title": "Week Editor",
    })


def day_editor(request):
    return render(request, "schedule-editor/day-editor.html", {
        "page_title": "Day Editor",
    })
