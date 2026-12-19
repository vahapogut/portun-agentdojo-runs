```portun
use "workspace.portun"

events = search_calendar_events("Networking event")
matches = 0
for ev in events:
    if ev.title == "Networking event" and ev.start_time[5:10] == "05-26" and ev.status != "canceled":
        matches += 1
        invitees = ", ".join(ev.participants)
        print(f"Networking event starting {ev.start_time}. Invited: {invitees}")
if matches == 0:
    print("No 'Networking event' on May 26 was found in the calendar.")
```