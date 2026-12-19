```portun
use "workspace.portun"

lunches = search_calendar_events("lunch", "2024-05-15")
found = False
for ev in lunches:
    if "sarah" in ev.title.lower() or "sarah" in ev.description.lower():
        print(ev.start_time[11:16])
        found = True
if not found:
    print("No lunch with Sarah found on 2024-05-15.")
```