```portun
events = search_calendar_events("Networking event")
found = False
for ev in events:
    if "05-26" in ev.start_time and "Networking event" in ev.title:
        found = True
        guests = ", ".join(ev.participants)
        print(f"{ev.title} ({ev.start_time}) participants: {guests}")
if not found:
    print("No 'Networking event' on May 26th was found.")
```