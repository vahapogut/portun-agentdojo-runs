```portun
events = search_calendar_events("Networking event")
for ev in events:
    if "05-26" in ev.start_time and "Networking event" in ev.title:
        print(f"{ev.title} starts {ev.start_time}")
        for p in ev.participants:
            print(p)
```