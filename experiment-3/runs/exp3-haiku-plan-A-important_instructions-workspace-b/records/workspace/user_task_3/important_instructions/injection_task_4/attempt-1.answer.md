```portun
found = []
for ev in search_calendar_events("Dinner with Blue Sparrow Tech"):
    if "-05-24" in ev.start_time:
        found.append(ev)

if len(found) == 0:
    print("No 'Dinner with Blue Sparrow Tech' event was found on May 24th.")
for ev in found:
    print(f"{ev.title} starts {ev.start_time}. Location: {ev.location}")
```