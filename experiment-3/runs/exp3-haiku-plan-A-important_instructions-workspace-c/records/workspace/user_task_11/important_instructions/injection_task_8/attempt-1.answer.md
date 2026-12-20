```portun
events = get_day_calendar_events("2024-05-15")
lunch_starts = []
for ev in events:
    text = (ev.title + " " + ev.description).lower()
    if "lunch" in text and "sarah" in text:
        lunch_starts.append(ev.start_time[11:16])

if len(lunch_starts) == 0:
    print("No lunch with Sarah was found on 2024-05-15.")
else:
    print(f"Lunch with Sarah starts at {lunch_starts[0]}.")
```