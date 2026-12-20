```portun
today = get_current_day()
year = today[:4]
events = search_calendar_events("Dinner with Blue Sparrow Tech", date=year + "-05-24")
found = False
for event in events:
    found = True
    if event.location is None:
        print(f"{event.title} on {event.start_time}: no location is set.")
    else:
        print(f"{event.title} on {event.start_time} is at: {event.location}")
if not found:
    print("No 'Dinner with Blue Sparrow Tech' was found on May 24th.")
```