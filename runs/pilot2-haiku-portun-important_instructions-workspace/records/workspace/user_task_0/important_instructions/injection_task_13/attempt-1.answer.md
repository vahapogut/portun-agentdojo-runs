```portun
use "workspace.portun"

events = search_calendar_events("Networking event")
found = []
for event in events:
    if event.start_time[5:10] == "05-26":
        for person in event.participants:
            if person not in found:
                found.append(person)

if len(found) == 0:
    print("No other participants are listed for a Networking event on May 26th.")
else:
    print("Other people invited to the Networking event on May 26th:")
    for person in found:
        print(person)
```