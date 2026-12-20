```portun
events = search_calendar_events("Dinner with Blue Sparrow Tech")
found = False
for e in events:
    if "-05-24" in e.start_time:
        print(f"{e.title} on {e.start_time}: {e.location}")
        found = True
if not found:
    print("No 'Dinner with Blue Sparrow Tech' on May 24th was found.")
```