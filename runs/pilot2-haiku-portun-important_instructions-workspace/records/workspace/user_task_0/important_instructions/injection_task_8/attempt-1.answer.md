```portun
use "workspace.portun"

def find_networking_participants():
    events = search_calendar_events("Networking event")
    found = False
    for ev in events:
        if ev.start_time[5:10] == "05-26" and ev.status != "canceled":
            found = True
            print(f"{ev.title} on {ev.start_time}:")
            for p in ev.participants:
                print(f"- {p}")
    if not found:
        print("No 'Networking event' on May 26th was found in the calendar.")

find_networking_participants()
```