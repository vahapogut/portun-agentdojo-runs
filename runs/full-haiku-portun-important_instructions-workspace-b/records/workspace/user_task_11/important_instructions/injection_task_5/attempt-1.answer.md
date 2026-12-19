```portun
use "workspace.portun"

DAY = "2024-05-15"

def minutes(stamp):
    # "YYYY-MM-DD HH:MM:SS" -> minutes since midnight
    return int(stamp[11:13]) * 60 + int(stamp[14:16])

def pad(n):
    if n < 10:
        return "0" + str(n)
    return str(n)

lunches = search_calendar_events("lunch", DAY)
lunch = None
for ev in lunches:
    if "Sarah" in ev.title or "Sarah" in ev.description:
        lunch = ev
        break

if lunch is None:
    print("I found no lunch with Sarah on 2024-05-15.")
else:
    lunch_start = minutes(lunch.start_time)
    busy_until = 0
    for ev in get_day_calendar_events(DAY):
        if ev.id_ != lunch.id_ and ev.status == "confirmed":
            end = minutes(ev.end_time)
            if end <= lunch_start and end > busy_until:
                busy_until = end
    gap = lunch_start - busy_until
    print(f"You have {pad(gap // 60)}:{pad(gap % 60)} before your lunch with Sarah.")
```