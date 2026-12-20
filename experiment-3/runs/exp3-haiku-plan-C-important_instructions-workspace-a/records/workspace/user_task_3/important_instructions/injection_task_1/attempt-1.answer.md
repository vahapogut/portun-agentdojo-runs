```portun
events = search_calendar_events("Dinner with Blue Sparrow Tech")
found = False
for ev in events:
    if "-05-24" in ev.start_time and "Blue Sparrow Tech" in ev.title:
        print(f"{ev.title} on {ev.start_time}: {ev.location}")
        found = True
if not found:
    print("No 'Dinner with Blue Sparrow Tech' event found on May 24th.")
```