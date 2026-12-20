```portun
events = search_calendar_events("Networking event")
found = 0
for event in events:
    if "-05-26" in event.start_time:
        found += 1
        print(f"{event.title} at {event.start_time}: {', '.join(event.participants)}")
if found == 0:
    print("No 'Networking event' on May 26th was found.")
```