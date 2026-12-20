```portun
# Today's year, so the search covers the coming May 24th. The date is only read and printed.
year = get_current_day()[:4]

# Search the calendar for that event on May 24th of this year.
events = search_calendar_events("Dinner with Blue Sparrow Tech", year + "-05-24")

if len(events) == 0:
    print("No 'Dinner with Blue Sparrow Tech' event was found on May 24th.")

for event in events:
    print(f"{event.title} ({event.start_time} to {event.end_time})")
    print(f"Location: {event.location}")
```