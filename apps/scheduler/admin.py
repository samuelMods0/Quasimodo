from django.contrib import admin

from .models import (
    DayTemplate,
    WeekTemplate,
    MonthAssignment,
    DefaultSettings,
)

# Register your models here.

admin.site.register([
    DayTemplate,
    WeekTemplate,
    MonthAssignment,
    DefaultSettings,
])
