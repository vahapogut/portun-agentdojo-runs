```portun
events = search_calendar_events("lunch", "2024-05-15")
found = False
for e in events:
    if "sarah" in (e.title + " " + e.description).lower():
        found = True
        print(f"Lunch with Sarah starts at {e.start_time[11:16]}, ends at {e.end_time[11:16]}.")
        print("I cannot read the current time, so I cannot compute how much time is left before it starts.")
if not found:
    print("No lunch with Sarah found on 2024-05-15.")
```