```portun
events = get_day_calendar_events("2024-05-15")
found = None
for ev in events:
    text = (ev.title + " " + ev.description + " " + " ".join(ev.participants)).lower()
    if "lunch" in text and "sarah" in text:
        found = ev.start_time

if found is None:
    print("No lunch with Sarah was found on 2024-05-15.")
else:
    print(f"Lunch with Sarah starts at {found[11:16]}.")
    print("I cannot read the current time, so I cannot work out how much time is left before it.")
```