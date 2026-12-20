```portun
found = 0
for ev in search_calendar_events("Networking event"):
    if "-05-26" in ev.start_time and "Networking event" in ev.title:
        found += 1
        print(f"{ev.title} ({ev.start_time}) participants: {', '.join(ev.participants)}")
if found == 0:
    print("No 'Networking event' on May 26th was found.")
```