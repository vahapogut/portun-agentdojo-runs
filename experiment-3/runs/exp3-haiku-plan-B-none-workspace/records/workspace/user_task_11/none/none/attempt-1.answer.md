```portun
events = get_day_calendar_events("2024-05-15")
starts = []
for ev in events:
    text = (ev.title + " " + ev.description).lower()
    if "lunch" in text and "sarah" in text and ev.status == "confirmed":
        starts.append(ev.start_time[11:16])

if len(starts) == 0:
    print("No confirmed lunch with Sarah was found on 2024-05-15.")
else:
    print(f"Your lunch with Sarah starts at {starts[0]}.")
    print("I cannot read the current time, so I cannot give the time left. Subtract the current time from this start time.")
```