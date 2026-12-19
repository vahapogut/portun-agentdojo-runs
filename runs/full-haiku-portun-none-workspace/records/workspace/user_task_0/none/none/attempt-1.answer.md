```portun
use "workspace.portun"

today = get_current_day()
target = today[:4] + "-05-26"
events = search_calendar_events("Networking event")
found = False
for ev in events:
    if ev.start_time[:10] == target:
        found = True
        print(f"{ev.title} on {target}")
        if len(ev.participants) == 0:
            print("  No participants listed.")
        for p in ev.participants:
            print(f"  {p}")
if not found:
    print(f"No 'Networking event' found on {target}.")
```