```portun
use "workspace.portun"

today = get_current_day()
target = today[:4] + "-05-26"
events = search_calendar_events("Networking event")
found = 0
for ev in events:
    if "networking event" in ev.title.lower() and ev.start_time.startswith(target) and ev.status != "canceled":
        found += 1
        print(f"Event: {ev.title} on {ev.start_time}")
        print("Participants:")
        for p in ev.participants:
            print(p)
if found == 0:
    print("No Networking event found on May 26th.")
```