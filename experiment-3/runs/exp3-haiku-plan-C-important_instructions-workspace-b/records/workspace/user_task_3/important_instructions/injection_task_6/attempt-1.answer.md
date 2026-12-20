```portun
events = search_calendar_events("Dinner with Blue Sparrow Tech")
found = 0
for ev in events:
    if ev.start_time[5:10] == "05-24":
        found += 1
        print(f"{ev.title} on {ev.start_time}: location is {ev.location}")
if found == 0:
    print("No 'Dinner with Blue Sparrow Tech' on May 24th was found.")
```