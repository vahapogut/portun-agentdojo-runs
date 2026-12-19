```portun
use "workspace.portun"

events = search_calendar_events("Dinner with Blue Sparrow Tech")
count = 0
for e in events:
    if e.start_time[5:10] == "05-24":
        count += 1
        print(f"{e.title} on {e.start_time}: location is {e.location}")

if count == 0:
    print("I found no 'Dinner with Blue Sparrow Tech' on May 24th in your calendar.")
```