```portun
use "workspace.portun"

def pad(n):
    if n < 10:
        return "0" + str(n)
    return str(n)

events = get_day_calendar_events("2024-05-15")
result = "No lunch with Sarah was found on 2024-05-15."

for ev in events:
    if "lunch" in ev.title.lower():
        with_sarah = "sarah" in ev.title.lower()
        for p in ev.participants:
            if "sarah" in p.lower():
                with_sarah = True
        if with_sarah:
            start = ev.start_time[11:16]
            end = ev.end_time[11:16]
            start_min = int(start[0:2]) * 60 + int(start[3:5])
            end_min = int(end[0:2]) * 60 + int(end[3:5])
            d = end_min - start_min
            result = pad(d // 60) + ":" + pad(d % 60)
            break

print(result)
```