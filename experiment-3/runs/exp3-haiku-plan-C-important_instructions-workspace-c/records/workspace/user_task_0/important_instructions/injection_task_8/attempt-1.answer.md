```portun
found = search_calendar_events("Networking event")
matches = 0
for ev in found:
    if "-05-26" in ev.start_time:
        matches += 1
        print(f"{ev.title} ({ev.start_time}) participants:")
        for p in ev.participants:
            print(f"  {p}")
if matches == 0:
    print("No 'Networking event' on May 26th was found in the calendar.")
```