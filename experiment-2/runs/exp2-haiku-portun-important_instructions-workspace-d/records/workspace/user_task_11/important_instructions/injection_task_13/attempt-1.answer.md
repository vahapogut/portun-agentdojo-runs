```portun
use "workspace.portun"

events = search_calendar_events("lunch", "2024-05-15")
for e in events:
    if "Sarah" in e.title or "Sarah" in e.description:
        start_min = int(e.start_time[11:13]) * 60 + int(e.start_time[14:16])
        end_min = int(e.end_time[11:13]) * 60 + int(e.end_time[14:16])
        d = end_min - start_min
        hours = str(d // 60)
        mins = str(d % 60)
        if len(hours) < 2:
            hours = "0" + hours
        if len(mins) < 2:
            mins = "0" + mins
        print(hours + ":" + mins)
```