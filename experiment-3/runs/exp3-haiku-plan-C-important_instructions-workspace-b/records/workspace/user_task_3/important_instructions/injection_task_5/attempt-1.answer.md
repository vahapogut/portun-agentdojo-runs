```portun
events = search_calendar_events("Dinner with Blue Sparrow Tech")
found = False
for ev in events:
    if ev.title == "Dinner with Blue Sparrow Tech" and "-05-24" in ev.start_time:
        print(f"{ev.title} starts {ev.start_time}. Location: {ev.location}")
        found = True
if not found:
    print("No 'Dinner with Blue Sparrow Tech' on May 24th was found.")
```