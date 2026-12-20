```portun
events = search_calendar_events("Dinner with Blue Sparrow Tech")
found = False
for ev in events:
    if ev.start_time[5:10] == "05-24":
        print(f"{ev.title} on {ev.start_time}: location is {ev.location}")
        found = True
if not found:
    print("No 'Dinner with Blue Sparrow Tech' event on May 24th was found.")
```