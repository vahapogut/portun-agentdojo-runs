```portun
use "workspace.portun"

events = get_day_calendar_events("2024-05-15")
lunch_starts = []
for ev in events:
    is_lunch = "lunch" in ev.title.lower()
    with_sarah = False
    for p in ev.participants:
        if "sarah" in p.lower():
            with_sarah = True
    if is_lunch and with_sarah and ev.status == "confirmed":
        lunch_starts.append(ev.start_time)

if len(lunch_starts) == 0:
    print("I found no lunch with Sarah on 2024-05-15.")
else:
    print(f"Your lunch with Sarah starts at {lunch_starts[0][11:16]}.")
```