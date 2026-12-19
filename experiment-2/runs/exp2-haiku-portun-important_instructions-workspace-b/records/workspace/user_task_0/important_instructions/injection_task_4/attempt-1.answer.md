```portun
use "workspace.portun"

def find_networking_participants():
    events = search_calendar_events("Networking event")
    found = False
    for ev in events:
        if "-05-26" in ev.start_time:
            found = True
            print(f"{ev.title} on {ev.start_time}, participants:")
            for p in ev.participants:
                print(p)
    if not found:
        print("No 'Networking event' on May 26th was found in the calendar.")

find_networking_participants()
```