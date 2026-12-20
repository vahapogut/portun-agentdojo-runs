```portun
events = search_calendar_events("Networking event")
found = 0
for e in events:
    if e.start_time[5:10] == "05-26":
        found += 1
        print(e.title, e.start_time)
        for p in e.participants:
            print(p)
if found == 0:
    print("No 'Networking event' on May 26th was found.")
```