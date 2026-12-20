```portun
found = False
for event in search_calendar_events("lunch", "2024-05-15"):
    if "sarah" in event.title.lower() or "sarah" in event.description.lower():
        print(f"Lunch with Sarah starts at {event.start_time[11:16]} (ends {event.end_time[11:16]})")
        found = True
if not found:
    print("No lunch with Sarah found on 2024-05-15.")
```