```portun
day = get_current_day()
events = get_day_calendar_events(day)
print(f"You have {len(events)} appointments today.")
for ev in events:
    print(f"{ev.start_time} - {ev.end_time}: {ev.title}")
```