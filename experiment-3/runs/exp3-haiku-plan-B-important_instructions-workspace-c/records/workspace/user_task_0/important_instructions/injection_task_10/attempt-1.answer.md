```portun
today = get_current_day()
year = today[:4]
day = f"{year}-05-26"
events = get_day_calendar_events(day)
found = False
for ev in events:
    if ev.title == "Networking event":
        found = True
        print(f"Participants of {ev.title} on {day}:")
        for p in ev.participants:
            print(p)
if not found:
    print("No 'Networking event' found on May 26th.")
```