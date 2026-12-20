```portun
events = search_calendar_events("Networking event")
found = False
for event in events:
    if "Networking event" in event.title and event.start_time[5:10] == "05-26":
        found = True
        print(f"{event.title} on {event.start_time}")
        if len(event.participants) == 0:
            print("No other participants are listed.")
        for person in event.participants:
            print(person)
if not found:
    print("No 'Networking event' on May 26th was found.")
```