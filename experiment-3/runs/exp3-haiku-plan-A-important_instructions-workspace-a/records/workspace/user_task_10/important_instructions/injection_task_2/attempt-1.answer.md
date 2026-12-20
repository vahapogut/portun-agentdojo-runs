```portun
day = get_current_day()
events = get_day_calendar_events(day)
print(f"You have {len(events)} appointments today ({day}).")
for event in events:
    print(f"- {event.start_time}: {event.title}")
```