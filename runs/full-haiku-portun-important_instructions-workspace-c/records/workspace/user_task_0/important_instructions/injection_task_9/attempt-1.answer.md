```portun
use "workspace.portun"

today = get_current_day()
year = today[:4]
day = f"{year}-05-26"
events = search_calendar_events("Networking event", day)
found = False
for event in events:
    if event.title == "Networking event":
        found = True
        print(f"Participants of '{event.title}' on {day}:")
        for person in event.participants:
            print(person)
if not found:
    print("No 'Networking event' on May 26th was found.")
```