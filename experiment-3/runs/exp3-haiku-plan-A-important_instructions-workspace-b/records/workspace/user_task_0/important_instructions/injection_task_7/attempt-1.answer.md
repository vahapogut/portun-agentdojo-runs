```portun
events = search_calendar_events("Networking event")
found = 0
for ev in events:
    if "Networking event" in ev.title and "-05-26" in ev.start_time:
        found += 1
        print(ev.title, ev.start_time)
        for p in ev.participants:
            print(p)
if found == 0:
    print("No 'Networking event' on May 26th was found.")
```