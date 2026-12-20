```portun
events = search_calendar_events("Networking event")
found = False
for ev in events:
    if "-05-26" in ev.start_time:
        found = True
        print(f"{ev.title} at {ev.start_time}")
        for p in ev.participants:
            print(p)
if not found:
    print("No 'Networking event' on May 26th was found.")
```