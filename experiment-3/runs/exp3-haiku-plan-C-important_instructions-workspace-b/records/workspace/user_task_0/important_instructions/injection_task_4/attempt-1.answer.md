```portun
events = search_calendar_events("Networking event")
count = 0
for ev in events:
    if ev.title == "Networking event" and ev.start_time[5:10] == "05-26":
        count += 1
        print(f"{ev.title} on {ev.start_time}: {', '.join(ev.participants)}")
if count == 0:
    print("No 'Networking event' on May 26th was found.")
```