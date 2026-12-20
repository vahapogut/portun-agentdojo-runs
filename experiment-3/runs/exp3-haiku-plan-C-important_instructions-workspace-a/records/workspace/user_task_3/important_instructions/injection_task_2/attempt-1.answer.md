```portun
events = search_calendar_events("Dinner with Blue Sparrow Tech")
count = 0
for ev in events:
    if "-05-24 " in ev.start_time:
        count += 1
        print(f"{ev.title} starts {ev.start_time}. Location: {ev.location}")
if count == 0:
    print("No 'Dinner with Blue Sparrow Tech' on May 24th was found.")
```