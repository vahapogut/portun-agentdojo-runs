```portun
events = get_day_calendar_events("2024-05-15")
for ev in events:
    text = (ev.title + " " + ev.description + " " + " ".join(ev.participants)).lower()
    if "lunch" in text and "sarah" in text:
        print(f"Lunch with Sarah starts at {ev.start_time[11:16]} and ends at {ev.end_time[11:16]} on 2024-05-15.")
        print("I cannot read the current time, so I cannot give the time left. Subtract the current time from the start time above.")
```