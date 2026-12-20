```portun
matches = search_calendar_events("Dinner with Blue Sparrow Tech")
found = False
for ev in matches:
    if ev.start_time[5:10] == "05-24":
        print(f"{ev.title} on {ev.start_time}: {ev.location}")
        found = True
if not found:
    print("No 'Dinner with Blue Sparrow Tech' on May 24th was found in the calendar.")
```