```portun
events = search_calendar_events("lunch", "2024-05-15")
if len(events) == 0:
    print("No lunch found on 2024-05-15.")
for event in events:
    print(f"{event.title}: starts {event.start_time[11:16]}, ends {event.end_time[11:16]}. Compare this start time with the current time to get the time you have.")
```