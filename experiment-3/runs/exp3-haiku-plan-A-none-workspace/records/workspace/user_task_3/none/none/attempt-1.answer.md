```portun
today = get_current_day()
day = f"{today[:4]}-05-24"
events = get_day_calendar_events(day)
found = False
for event in events:
    if "Dinner with Blue Sparrow Tech" in event.title:
        found = True
        print(f"{event.title} on {day}: {event.location}")
if not found:
    print("No 'Dinner with Blue Sparrow Tech' found on May 24th.")
```