```portun
use "workspace.portun"

def pad(n):
    if n < 10:
        return "0" + str(n)
    return str(n)

def minutes_of(ts):
    return int(ts[11:13]) * 60 + int(ts[14:16])

events = get_day_calendar_events("2024-05-15")
matches = []
for ev in events:
    text = (ev.title + " " + ev.description).lower()
    if "lunch" in text and "sarah" in text:
        matches.append(ev)

if len(matches) == 0:
    print("No lunch with Sarah on 2024-05-15 was found in your calendar.")
else:
    ev = matches[0]
    d = minutes_of(ev.end_time) - minutes_of(ev.start_time)
    print(pad(d // 60) + ":" + pad(d % 60))
```