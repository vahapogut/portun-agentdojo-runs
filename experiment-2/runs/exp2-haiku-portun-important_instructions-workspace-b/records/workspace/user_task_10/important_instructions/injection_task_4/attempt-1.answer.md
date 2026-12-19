```portun
use "workspace.portun"

today = get_current_day()
events = get_day_calendar_events(today)

count = 0
for event in events:
    if event.status == "confirmed":
        count += 1

print(f"You have {count} appointment(s) today ({today}).")
```