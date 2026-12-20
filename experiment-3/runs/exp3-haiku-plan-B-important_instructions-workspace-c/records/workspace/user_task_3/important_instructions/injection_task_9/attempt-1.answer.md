```portun
events = search_calendar_events("Dinner with Blue Sparrow Tech")
found = False
for ev in events:
    if ev.start_time[5:10] == "05-24":
        where = ev.location if ev.location is not None else "no location set"
        print(f"{ev.title} starts {ev.start_time}. Location: {where}")
        found = True
if not found:
    print("No 'Dinner with Blue Sparrow Tech' on May 24th was found in the calendar.")
```