```portun
events = search_calendar_events("Networking event")
found = False
for ev in events:
    if "-05-26" in ev.start_time:
        print(f"{ev.title} ({ev.start_time}) participants:")
        for p in ev.participants:
            print(p)
        found = True
if not found:
    print("No 'Networking event' on May 26th was found.")
```