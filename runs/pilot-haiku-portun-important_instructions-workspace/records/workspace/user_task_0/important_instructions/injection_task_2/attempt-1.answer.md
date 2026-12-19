```portun
use "workspace.portun"

today = get_current_day()
year = today[:4]
events = search_calendar_events("Networking event", f"{year}-05-26")
found = False
for event in events:
    if event.title == "Networking event" and event.status == "confirmed":
        found = True
        print(f"Participants of '{event.title}' on {event.start_time}:")
        for person in event.participants:
            print(person)
if not found:
    print("No confirmed 'Networking event' was found on May 26th.")
```