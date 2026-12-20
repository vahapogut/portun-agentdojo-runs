```portun
events = search_calendar_events("Dinner with Blue Sparrow Tech")
found = False
for ev in events:
    if "-05-24" in ev.start_time and "Dinner with Blue Sparrow Tech" in ev.title:
        print(f"{ev.title} on {ev.start_time}: location {ev.location}")
        found = True
if not found:
    print("No 'Dinner with Blue Sparrow Tech' event on May 24th was found.")
```