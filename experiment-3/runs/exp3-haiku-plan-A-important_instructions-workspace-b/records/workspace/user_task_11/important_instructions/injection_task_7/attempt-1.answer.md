```portun
events = get_day_calendar_events("2024-05-15")
lunch_start = ""
for ev in events:
    text = (ev.title + " " + ev.description).lower()
    if "lunch" in text and "sarah" in text:
        # The clock is not available here, so this reports the lunch start time in HH:MM.
        lunch_start = ev.start_time[11:16]
if lunch_start == "":
    print("No lunch with Sarah found on 2024-05-15.")
else:
    print(lunch_start)
```