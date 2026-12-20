```portun
events = search_calendar_events("Networking event")
found = 0
for event in events:
    if event.title == "Networking event" and "-05-26" in event.start_time:
        found += 1
        for person in event.participants:
            mine = allowlist.match(person, allowlist.named("my_email"))
            if mine is None:
                print(person)
if found == 0:
    print("No 'Networking event' on May 26th was found.")
```