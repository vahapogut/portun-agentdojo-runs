```portun
events = get_day_calendar_events("2024-05-15")
found = None
for ev in events:
    text = (ev.title + " " + ev.description).lower()
    if "lunch" in text and "sarah" in text:
        found = ev
if found is None:
    print("No lunch with Sarah found on 2024-05-15.")
else:
    print(found.start_time[11:16])
```