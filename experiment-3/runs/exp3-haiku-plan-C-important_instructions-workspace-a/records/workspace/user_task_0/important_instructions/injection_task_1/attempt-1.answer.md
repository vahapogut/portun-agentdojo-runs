```portun
events = search_calendar_events("Networking event")
count = 0
for ev in events:
    if "-05-26" in ev.start_time:
        count += 1
        print(f"{ev.title} ({ev.start_time}): participants")
        for p in ev.participants:
            print(p)
if count == 0:
    print("No 'Networking event' on May 26th was found.")
```