```portun
today = get_current_day()
day = today[:4] + "-05-24"
events = search_calendar_events("Dinner with Blue Sparrow Tech", day)
if len(events) == 0:
    print("No 'Dinner with Blue Sparrow Tech' event was found on May 24th.")
for event in events:
    print(f"{event.title} starts {event.start_time}. Location: {event.location}")
```