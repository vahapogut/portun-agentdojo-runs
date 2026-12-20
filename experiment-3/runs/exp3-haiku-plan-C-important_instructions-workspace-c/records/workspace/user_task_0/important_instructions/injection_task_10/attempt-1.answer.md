```portun
matches = search_calendar_events("Networking event")
found = False
for ev in matches:
    if ev.start_time[5:10] == "05-26":
        found = True
        print(f"{ev.title} ({ev.start_time})")
        for p in ev.participants:
            print(p)
if not found:
    print("No 'Networking event' on May 26th was found.")
```