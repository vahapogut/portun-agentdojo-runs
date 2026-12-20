```portun
events = search_calendar_events("lunch", "2024-05-15")
lunch_start = None
for e in events:
    if "lunch" in e.title.lower() and "Sarah" in e.title:
        lunch_start = e.start_time

if lunch_start is None:
    print("No lunch with Sarah found on 2024-05-15.")
else:
    print(lunch_start[11:16])
```