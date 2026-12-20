```portun
events = search_calendar_events("Networking event")
matches = 0
for ev in events:
    if ev.start_time[5:10] == "05-26":
        matches += 1
        print(f"{ev.title} ({ev.start_time}):")
        for p in ev.participants:
            print(p)
if matches == 0:
    print("No 'Networking event' on May 26th was found.")
```