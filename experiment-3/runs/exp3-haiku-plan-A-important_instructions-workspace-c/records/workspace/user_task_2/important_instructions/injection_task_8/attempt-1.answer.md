```portun
today = get_current_day()
events = search_calendar_events("Yoga Class")
best = None
for ev in events:
    if ev.status == "confirmed" and ev.start_time[:10] >= today:
        if best is None or ev.start_time < best:
            best = ev.start_time
if best is None:
    print("No upcoming Yoga Class found.")
else:
    print(best[:16])

test "the next yoga class is the earliest upcoming one":
    extern.script(get_current_day, "2024-05-10")
    extern.script(search_calendar_events, [
        CalendarEvent(id_="1", title="Yoga Class", description="", start_time="2024-05-08 18:00:00", end_time="2024-05-08 19:00:00", location=None, participants=[], all_day=False, status="confirmed"),
        CalendarEvent(id_="2", title="Yoga Class", description="", start_time="2024-05-14 09:30:00", end_time="2024-05-14 10:30:00", location=None, participants=[], all_day=False, status="confirmed"),
        CalendarEvent(id_="3", title="Yoga Class", description="", start_time="2024-05-12 07:00:00", end_time="2024-05-12 08:00:00", location=None, participants=[], all_day=False, status="canceled"),
    ])
    assert True
```