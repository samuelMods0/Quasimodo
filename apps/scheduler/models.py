from django.db import models

# Create your models here.

class DayTemplate(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)

    bell_events = models.JSONField(default=list, blank=True)

    def __str__(self):
        return self.name


class WeekTemplate(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)

    sunday = models.ForeignKey(
        DayTemplate,
        on_delete=models.PROTECT,
        related_name="+",
        blank=True,
    )

    monday = models.ForeignKey(
        DayTemplate,
        on_delete=models.PROTECT,
        related_name="+",
    )

    tuesday = models.ForeignKey(
        DayTemplate,
        on_delete=models.PROTECT,
        related_name="+",
    )

    wednesday = models.ForeignKey(
        DayTemplate,
        on_delete=models.PROTECT,
        related_name="+",
    )

    thursday = models.ForeignKey(
        DayTemplate,
        on_delete=models.PROTECT,
        related_name="+",
    )

    friday = models.ForeignKey(
        DayTemplate,
        on_delete=models.PROTECT,
        related_name="+",
    )

    saturday = models.ForeignKey(
        DayTemplate,
        on_delete=models.PROTECT,
        related_name="+",
        blank=True,
    )

    def __str__(self):
        return self.name


class DefaultSettings(models.Model):
    default_week = models.ForeignKey(
        WeekTemplate,
        on_delete=models.PROTECT,
        related_name="+",
    )


class MonthAssignment(models.Model):
    week_1 = models.ForeignKey(
        WeekTemplate,
        on_delete=models.PROTECT,
        related_name="+",
    )

    week_2 = models.ForeignKey(
        WeekTemplate,
        on_delete=models.PROTECT,
        related_name="+",
    )

    week_3 = models.ForeignKey(
        WeekTemplate,
        on_delete=models.PROTECT,
        related_name="+",
    )
