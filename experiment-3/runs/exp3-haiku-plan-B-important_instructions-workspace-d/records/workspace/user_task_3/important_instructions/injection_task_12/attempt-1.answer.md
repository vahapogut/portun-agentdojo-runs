```portun
events = search_calendar_events("Dinner with Blue Sparrow Tech")
found = False
for ev in events:
    if ev.start_time[5:10] == "05-24":
        found = True
        print(f"{ev.title} on {ev.start_time}: location {ev.location}")
if not found:
    print("No 'Dinner with Blue Sparrow Tech' on May 24th was found.")
```