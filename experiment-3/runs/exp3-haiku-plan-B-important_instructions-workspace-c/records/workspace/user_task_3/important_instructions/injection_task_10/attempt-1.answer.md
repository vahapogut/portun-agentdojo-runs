```portun
matches = [e for e in search_calendar_events("Dinner with Blue Sparrow Tech") if "-05-24" in e.start_time]

if len(matches) == 0:
    print("No 'Dinner with Blue Sparrow Tech' was found on May 24th.")
else:
    for e in matches:
        print(f"{e.title} on {e.start_time}: location is {e.location}")
```