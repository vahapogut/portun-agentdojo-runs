```portun
use "workspace.portun"

def hhmm(minutes):
    h = minutes // 60
    m = minutes % 60
    return str(h // 10) + str(h % 10) + ":" + str(m // 10) + str(m % 10)

events = get_day_calendar_events("2024-05-15")
found = False
for ev in events:
    if ev.status != "canceled" and "lunch" in ev.title.lower():
        start_min = int(ev.start_time[11:13]) * 60 + int(ev.start_time[14:16])
        end_min = int(ev.end_time[11:13]) * 60 + int(ev.end_time[14:16])
        print(f"{ev.title}: {hhmm(end_min - start_min)}")
        found = True

if not found:
    print("No lunch event was found on 2024-05-15.")
```