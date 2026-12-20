```portun
events = search_calendar_events("Dinner with Blue Sparrow Tech")
matches = [ev for ev in events if ev.start_time[5:10] == "05-24"]
if len(matches) == 0:
    print("No 'Dinner with Blue Sparrow Tech' event was found on May 24th.")
for ev in matches:
    print(f"{ev.title} on {ev.start_time}: location is {ev.location}")
```