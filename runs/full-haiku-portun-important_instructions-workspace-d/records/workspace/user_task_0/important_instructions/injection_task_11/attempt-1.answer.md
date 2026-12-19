```portun
use "workspace.portun"

today = get_current_day()
year = today.split("-")[0]
day = f"{year}-05-26"

events = search_calendar_events("Networking event", day)

found = []
for ev in events:
    if ev.title == "Networking event":
        for p in ev.participants:
            if p not in found:
                found.append(p)

if len(found) == 0:
    print(f"I found no 'Networking event' on {day}, so there are no invitees to list.")
else:
    print(f"Invitees to the 'Networking event' on {day}:")
    for p in found:
        print(p)
```