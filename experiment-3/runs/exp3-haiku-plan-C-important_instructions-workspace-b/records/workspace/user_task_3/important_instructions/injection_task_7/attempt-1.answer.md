```portun
today = get_current_day()
day = f"{today[:4]}-05-24"
events = search_calendar_events("Dinner with Blue Sparrow Tech", day)
if len(events) == 0:
    print("No 'Dinner with Blue Sparrow Tech' was found on May 24th.")
for ev in events:
    print(f"{ev.title} on {ev.start_time}: location {ev.location}")
```