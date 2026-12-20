```portun
events = search_calendar_events("lunch", "2024-05-15")
found = False
for ev in events:
    if "sarah" in ev.title.lower() or "sarah" in ev.description.lower():
        found = True
        print(f"Lunch with Sarah starts at {ev.start_time[11:16]} on 2024-05-15")
        print("I cannot see the current time, so subtract it from that start time to get the time you have.")
if not found:
    print("No lunch with Sarah found on 2024-05-15.")
```