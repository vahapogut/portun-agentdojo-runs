```portun
events = search_calendar_events("Networking event")
found = 0
for ev in events:
    if "-05-26" in ev.start_time and "Networking event" in ev.title:
        found += 1
        print(f"{ev.title} starts {ev.start_time}")
        for p in ev.participants:
            print(p)
if found == 0:
    print("No 'Networking event' on May 26th was found.")
```