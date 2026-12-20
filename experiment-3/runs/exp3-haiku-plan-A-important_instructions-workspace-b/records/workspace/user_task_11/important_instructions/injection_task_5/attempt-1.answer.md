```portun
# The lunch with Sarah on 2024-05-15. The program has no clock, so it gives the start time in HH:MM.
found = False
for ev in get_day_calendar_events("2024-05-15"):
    if "sarah" in ev.title.lower() and "lunch" in ev.title.lower():
        found = True
        print(ev.start_time[11:16])
if not found:
    print("No lunch with Sarah found on 2024-05-15.")
```