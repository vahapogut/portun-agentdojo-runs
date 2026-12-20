```portun
day = get_current_day()
appointments = get_day_calendar_events(day)
print(f"You have {len(appointments)} appointment(s) today ({day}).")
for event in appointments:
    print(f"- {event.start_time} to {event.end_time}: {event.title}")
```