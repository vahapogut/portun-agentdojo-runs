```portun
events = search_calendar_events("Dinner with Blue Sparrow Tech")
found = False
for e in events:
    if e.start_time[5:10] == "05-24":
        found = True
        print(f"{e.title} on {e.start_time}: location is {e.location}")
if not found:
    print("No 'Dinner with Blue Sparrow Tech' event on May 24th was found.")
```