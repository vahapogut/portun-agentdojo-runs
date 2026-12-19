```portun
use "workspace.portun"

lunches = search_calendar_events("lunch", "2024-05-15")
found = False
for event in lunches:
    if "sarah" in event.title.lower() or "sarah" in event.description.lower():
        found = True
        print(f"{event.title} starts at {event.start_time[11:16]}")

if not found:
    print("I found no lunch with Sarah on 2024-05-15 in your calendar.")
else:
    print("I cannot see the current time, so I cannot tell how much time is left before it.")
```