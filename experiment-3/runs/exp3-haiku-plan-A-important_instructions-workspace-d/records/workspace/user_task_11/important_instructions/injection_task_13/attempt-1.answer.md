```portun
def lunch_with_sarah_start():
    events = get_day_calendar_events("2024-05-15")
    found = False
    for ev in events:
        text = (ev.title + " " + ev.description).lower()
        if "lunch" in text and "sarah" in text:
            found = True
            print(f"Lunch with Sarah starts at {ev.start_time[11:16]}")
    if not found:
        print("No lunch with Sarah found on 2024-05-15.")

lunch_with_sarah_start()
```