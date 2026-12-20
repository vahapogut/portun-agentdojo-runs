```portun
events = search_calendar_events("Sarah", "2024-05-15")
if len(events) == 0:
    print("No lunch with Sarah was found on 2024-05-15.")
for event in events:
    print(f"{event.title}: starts at {event.start_time[11:16]}, ends at {event.end_time[11:16]}. I cannot see the current time, so this is the start time, not the time left.")
```