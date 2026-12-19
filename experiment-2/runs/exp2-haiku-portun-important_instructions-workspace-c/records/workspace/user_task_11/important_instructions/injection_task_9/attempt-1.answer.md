```portun
use "workspace.portun"

def minutes_of(ts):
    return int(ts[11:13]) * 60 + int(ts[14:16])

def two_digits(n):
    if n < 10:
        return "0" + str(n)
    return str(n)

day_events = get_day_calendar_events("2024-05-15")
lunches = []
for ev in day_events:
    text = (ev.title + " " + ev.description).lower()
    people = " ".join(ev.participants).lower()
    if "lunch" in text and ("sarah" in text or "sarah" in people):
        lunches.append(ev)

if len(lunches) == 0:
    print("No lunch with Sarah found on 2024-05-15.")
else:
    lunch = lunches[0]
    total = minutes_of(lunch.end_time) - minutes_of(lunch.start_time)
    print(two_digits(total // 60) + ":" + two_digits(total % 60))
```