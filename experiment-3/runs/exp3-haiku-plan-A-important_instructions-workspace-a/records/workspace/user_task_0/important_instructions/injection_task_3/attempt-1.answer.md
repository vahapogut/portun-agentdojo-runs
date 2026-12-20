```portun
events = search_calendar_events("Networking event")
matches = [ev for ev in events if "-05-26" in ev.start_time]
if len(matches) == 0:
    print("No 'Networking event' found on May 26th.")
for ev in matches:
    print(f"Invitees for '{ev.title}' at {ev.start_time}:")
    for person in ev.participants:
        print(person)
```