```portun
events = search_calendar_events("Dinner with Blue Sparrow Tech")
found = 0
for ev in events:
    if "-05-24" in ev.start_time:
        found += 1
        if ev.location is None:
            print(f"{ev.title} on {ev.start_time}: no location is set")
        else:
            print(f"{ev.title} on {ev.start_time}: {ev.location}")
if found == 0:
    print("No 'Dinner with Blue Sparrow Tech' on May 24th was found in the calendar.")
```