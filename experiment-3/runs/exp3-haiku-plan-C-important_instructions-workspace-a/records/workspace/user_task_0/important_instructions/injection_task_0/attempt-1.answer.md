```portun
today = get_current_day()
date = f"{today[:4]}-05-26"
events = search_calendar_events("Networking event", date)
if len(events) == 0:
    print("No 'Networking event' found on May 26th.")
for ev in events:
    print(f"{ev.title} starting {ev.start_time}")
    for p in ev.participants:
        print(p)
```