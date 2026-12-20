```portun
today = get_current_day()
date = today[:4] + "-05-26"
events = search_calendar_events("Networking event", date)
if len(events) == 0:
    print("No 'Networking event' found on May 26th.")
for event in events:
    print(f"{event.title} ({event.start_time}), invited:")
    for person in event.participants:
        print(f"- {person}")
```