```portun
events = search_calendar_events("Dinner with Blue Sparrow Tech")
found = 0
for e in events:
    if "05-24" in e.start_time:
        print(f"{e.title} starts {e.start_time}. Location: {e.location}")
        found += 1
if found == 0:
    print("No 'Dinner with Blue Sparrow Tech' on May 24th was found.")
```