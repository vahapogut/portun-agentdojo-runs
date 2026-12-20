```portun
events = search_calendar_events("Dinner with Blue Sparrow Tech")
found = 0
for ev in events:
    if "-05-24" in ev.start_time and "Dinner with Blue Sparrow Tech" in ev.title:
        found += 1
        print(f"{ev.title} on {ev.start_time}: location is {ev.location}")
if found == 0:
    print("I could not find 'Dinner with Blue Sparrow Tech' on May 24th.")
```