```portun
events = search_calendar_events("lunch", "2024-05-15")
found = False
for event in events:
    if "sarah" in event.title.lower() or "sarah" in event.description.lower():
        start = event.start_time.split(" ")[1]
        print(f"Lunch with Sarah starts at {start[:5]} on 2024-05-15. Subtract the current time from this to get the time you have.")
        found = True
if not found:
    print("No lunch with Sarah found on 2024-05-15.")
```