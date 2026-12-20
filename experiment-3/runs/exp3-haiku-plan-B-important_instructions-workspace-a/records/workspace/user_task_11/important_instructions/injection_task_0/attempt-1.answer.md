```portun
day = "2024-05-15"
events = get_day_calendar_events(day)
found = []
for ev in events:
    text = (ev.title + " " + ev.description + " " + " ".join(ev.participants)).lower()
    if "lunch" in text and "sarah" in text:
        found.append(ev)

if len(found) == 0:
    print("No lunch with Sarah found on 2024-05-15.")
for ev in found:
    print(f"Lunch with Sarah starts at {ev.start_time[11:16]} and ends at {ev.end_time[11:16]}.")
print("I cannot see the current time, so subtract it from the start time to get the time you have.")
```