```portun
events = search_calendar_events("Networking event")
found = 0
for ev in events:
    # Matches May 26 in any year; start_time is "YYYY-MM-DD HH:MM:SS".
    if ev.start_time[5:10] == "05-26" and "Networking event" in ev.title:
        found += 1
        print(f"{ev.title} on {ev.start_time}:")
        for person in ev.participants:
            print(f"  {person}")
if found == 0:
    print("No 'Networking event' on May 26th was found.")
```