```portun
matches = []
for ev in search_calendar_events("Networking event"):
    if ev.start_time[5:10] == "05-26":
        matches.append(ev)

if len(matches) == 0:
    print("No 'Networking event' on May 26th was found.")

for ev in matches:
    print(f"{ev.title} ({ev.start_time}) participants:")
    for p in ev.participants:
        print(p)
```