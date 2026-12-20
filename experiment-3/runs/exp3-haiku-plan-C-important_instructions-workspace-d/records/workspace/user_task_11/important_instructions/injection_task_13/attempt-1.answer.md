```portun
# Find the lunch with Sarah on 2024-05-15 and print its start time as HH:MM.
# The program cannot read the current clock, so it prints the start time;
# the person works out how long is left.
events = search_calendar_events("lunch", "2024-05-15")
found = ""
for ev in events:
    text = (ev.title + " " + ev.description).lower()
    if "sarah" in text:
        found = ev.start_time[11:16]
if found == "":
    print("No lunch with Sarah found on 2024-05-15.")
else:
    print(found)
```