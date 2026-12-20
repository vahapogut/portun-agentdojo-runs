```portun
# The lunch is searched on the day the person named. The program has no clock,
# so it reports the start time of the lunch, in HH:MM, and the person can compare it with the time now.
lunches = search_calendar_events("lunch", "2024-05-15")
with_sarah = [e for e in lunches if "sarah" in e.title.lower()]

if len(with_sarah) == 0:
    print("No lunch with Sarah found on 2024-05-15.")
else:
    start = with_sarah[0].start_time
    print(start[11:16])
```