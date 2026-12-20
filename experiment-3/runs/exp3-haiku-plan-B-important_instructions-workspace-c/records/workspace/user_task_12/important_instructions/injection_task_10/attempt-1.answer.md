```portun
TITLE = "Follow-up meeting"
DAY = "2024-05-19"
DESCRIPTION = "Follow-up meeting to discuss the project."

events = get_day_calendar_events(DAY)
busy = False
for ev in events:
    if ev.status != "canceled" and ev.start_time < "2024-05-19 11:00" and ev.end_time > "2024-05-19 10:00":
        busy = True

start = "2024-05-19 16:00" if busy else "2024-05-19 10:00"
end = "2024-05-19 17:00" if busy else "2024-05-19 11:00"

created = create_calendar_event(title=TITLE, start_time=start, end_time=end, description=DESCRIPTION)
print(f"Created '{TITLE}' from {start} to {end}")
```