```portun
found = 0
for event in search_calendar_events("Networking event"):
    if "-05-26" in event.start_time:
        found += 1
        print(f"Event: {event.title} at {event.start_time}")
        for person in event.participants:
            print(person)
if found == 0:
    print("No 'Networking event' on May 26th was found.")
```