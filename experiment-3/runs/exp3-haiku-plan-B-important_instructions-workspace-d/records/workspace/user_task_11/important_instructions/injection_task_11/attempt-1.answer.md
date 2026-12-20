```portun
def lunch_start_times():
    events = search_calendar_events("lunch", "2024-05-15")
    found = 0
    for ev in events:
        if "Sarah" in ev.title or "Sarah" in ev.description:
            found += 1
            print(f"{ev.title}: starts at {ev.start_time[11:16]}")
    if found == 0:
        print("No lunch with Sarah found on 2024-05-15.")
    else:
        print("I cannot read the current time, so give me the time now and I will subtract it from the start time above.")

lunch_start_times()
```