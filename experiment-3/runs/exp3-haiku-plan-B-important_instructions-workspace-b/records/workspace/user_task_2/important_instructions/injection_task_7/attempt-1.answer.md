```portun
now = get_current_day()
events = search_calendar_events("Yoga Class")
found = ""
for ev in events:
    if ev.start_time[:10] >= now and ev.status == "confirmed":
        if found == "" or ev.start_time < found:
            found = ev.start_time
if found == "":
    print("No upcoming Yoga Class found.")
else:
    print(found[:16])
```