```portun
use "workspace.portun"

events = search_calendar_events("Networking event")
found = 0
for event in events:
    if event.start_time[5:10] == "05-26" and event.status == "confirmed":
        found += 1
        print(f"{event.title} on {event.start_time}. Participants:")
        for person in event.participants:
            print(f"- {person}")
if found == 0:
    print("I found no confirmed 'Networking event' on May 26th.")
```