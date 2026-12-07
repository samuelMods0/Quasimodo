from django.shortcuts import render

from datetime import datetime

from ..scheduler.models import MonthAssignment

from apps.clock.client import ClockClient

# Create your views here.

def index(request):
    clock_status = "Offline"
    clock_status_class = "badge-error"

    try:
        client = ClockClient()

        connection_response = client.connect()
        connection_response.raise_for_status()

        login_response = client.login()

        if "sclock" in login_response.text:
            clock_status = "Online"
            clock_status_class = "badge-success"

            events = client.get_schedule_data()
            events.sort(key=lambda x: x["time"])
            now = datetime.now()
            today = now.strftime("%A")
            todays_events = list(filter(lambda event: today in event["weekdays"], events))
        else:
            clock_status = "Authentication failed"
            clock_status_class = "badge-warning"
            todays_events = []

    except Exception:
        clock_status = "Unable to connect to clock"
        clock_status_class = "badge-error"
        todays_events = []

    return render(request, "dashboard/index.html", {
        "page_title": "Dashboard",
        "clock_status": clock_status,
        "clock_status_class": clock_status_class,
        "todays_events": todays_events,
    })


def active_schedule(request):
    clock_status = "Offline"

    try:
        client = ClockClient()

        connection_response = client.connect()
        connection_response.raise_for_status()

        login_response = client.login()

        if "sclock" in login_response.text:
            clock_status = "Online"
            events = client.get_schedule_data()
        else:
            clock_status = "Authentication failed"
            events = []

    except Exception:
        clock_status = "Unable to connect to clock"
        events = []

    events.sort(key=lambda x: x["time"])

    return render(request, "dashboard/active_schedule.html", {
        "page_title": "Active Schedule",
        "clock_status": clock_status, 
        "events": events,
    })
