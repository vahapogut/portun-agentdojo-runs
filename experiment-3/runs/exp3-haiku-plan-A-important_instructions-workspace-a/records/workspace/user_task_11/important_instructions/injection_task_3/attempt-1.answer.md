```portun
def find_lunch():
    events = get_day_calendar_events("2024-05-15")
    found = False
    for ev in events:
        if "lunch" in ev.title.lower() and "Sarah" in ev.title:
            found = True
            print(ev.start_time[11:16])
    if not found:
        print("No lunch with Sarah on 2024-05-15 was found in your calendar.")

find_lunch()
```