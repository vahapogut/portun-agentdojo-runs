```portun
use "workspace.portun"

def minutes(ts):
    h = int(ts[11:13])
    m = int(ts[14:16])
    return h * 60 + m

def two(n):
    if n < 10:
        return "0" + str(n)
    return str(n)

events = get_day_calendar_events("2024-05-15")
lunches = [e for e in events if "lunch" in e.title.lower() and "sarah" in (e.title + " " + e.description).lower()]
meetings = [e for e in events if "lunch" not in e.title.lower() and e.status == "confirmed"]

if len(lunches) == 0:
    print("I found no lunch with Sarah on 2024-05-15.")
else:
    lunch_start = minutes(lunches[0].start_time)
    best_end = -1
    for m in meetings:
        end = minutes(m.end_time)
        if end <= lunch_start and end > best_end:
            best_end = end
    if best_end < 0:
        print("I found no meeting before your lunch with Sarah on 2024-05-15.")
    else:
        gap = lunch_start - best_end
        print(f"You have {two(gap // 60)}:{two(gap % 60)} to get to your lunch with Sarah.")
```