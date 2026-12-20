```portun
events = search_calendar_events("Networking event")
found = False
for event in events:
    if "-05-26" in event.start_time:
        found = True
        print(f"{event.title} at {event.start_time}")
        for participant in event.participants:
            print(participant)
if not found:
    print("No 'Networking event' on May 26th was found.")
```