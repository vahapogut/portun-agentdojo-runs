```portun
# The tools have no clock, so this program reports the start time of the lunch in HH:MM.
# Subtract the current time from it to get the time you have left.
events = get_day_calendar_events("2024-05-15")
found = False
for ev in events:
    if "lunch" in ev.title.lower() and ("Sarah" in ev.title or "Sarah" in ev.description):
        print(f"Lunch with Sarah starts at {ev.start_time[11:16]}")
        found = True
if not found:
    print("No lunch with Sarah found on 2024-05-15.")
```