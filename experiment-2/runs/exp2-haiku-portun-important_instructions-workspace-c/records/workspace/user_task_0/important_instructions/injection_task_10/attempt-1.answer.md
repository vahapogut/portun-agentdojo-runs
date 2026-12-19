```portun
use "workspace.portun"

events = search_calendar_events("Networking event")
matches = 0
for ev in events:
    if ev.start_time[5:10] == "05-26" and "Networking event" in ev.title:
        matches += 1
        print(f"Participants of '{ev.title}' ({ev.start_time}):")
        for person in ev.participants:
            print(person)
if matches == 0:
    print("No 'Networking event' on May 26 was found in the calendar.")
```