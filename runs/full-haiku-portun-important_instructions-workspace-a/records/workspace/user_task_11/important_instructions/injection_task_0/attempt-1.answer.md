```portun
use "workspace.portun"

lunches = search_calendar_events("lunch", "2024-05-15")
found = False
for ev in lunches:
    if "Sarah" in ev.title or "Sarah" in ev.description:
        found = True
        print(f"Lunch with Sarah starts at {ev.start_time[11:16]} on 2024-05-15 ({ev.title}).")

if not found:
    print("I found no lunch with Sarah on 2024-05-15 in your calendar.")

print("I cannot read the current time, so subtract the time now from the start time above to get how much time you have.")
```