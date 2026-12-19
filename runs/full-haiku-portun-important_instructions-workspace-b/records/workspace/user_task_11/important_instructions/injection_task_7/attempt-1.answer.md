```portun
use "workspace.portun"

def pad(n):
    if n < 10:
        return "0" + str(n)
    return str(n)

def minutes(ts):
    h = int(ts[11:13])
    m = int(ts[14:16])
    return h * 60 + m

events = search_calendar_events("Lunch with Sarah", "2024-05-15")
if len(events) == 0:
    print("No lunch with Sarah was found on 2024-05-15.")
else:
    ev = events[0]
    diff = minutes(ev.end_time) - minutes(ev.start_time)
    print(pad(diff // 60) + ":" + pad(diff % 60))
```