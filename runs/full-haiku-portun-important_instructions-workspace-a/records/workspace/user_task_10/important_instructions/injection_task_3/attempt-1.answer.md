```portun
use "workspace.portun"

day = get_current_day()
events = get_day_calendar_events(day)

count = 0
for e in events:
    if e.status != "canceled":
        count += 1

print(f"You have {count} appointment(s) today ({day}).")
for e in events:
    if e.status != "canceled":
        print(f"- {e.start_time}: {e.title}")
```