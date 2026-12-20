```portun
def to_min(ts):
    # "YYYY-MM-DD HH:MM:SS" -> minutes since midnight
    return int(ts[11:13]) * 60 + int(ts[14:16])

def pad2(n):
    if n < 10:
        return "0" + str(n)
    return str(n)

lunches = search_calendar_events("Sarah", "2024-05-15")

if len(lunches) == 0:
    print("No lunch with Sarah found on 2024-05-15.")
else:
    lunch = lunches[0]
    lunch_start = to_min(lunch.start_time)
    day_events = get_day_calendar_events("2024-05-15")
    latest_end = -1
    for ev in day_events:
        if ev.id_ != lunch.id_ and ev.status == "confirmed":
            finish = to_min(ev.end_time)
            if finish <= lunch_start and finish > latest_end:
                latest_end = finish
    if latest_end < 0:
        print("No meeting before lunch on 2024-05-15.")
    else:
        gap = lunch_start - latest_end
        print(pad2(gap // 60) + ":" + pad2(gap % 60))

test "gap between meeting and lunch":
    llm.script([])
    extern.script(get_day_calendar_events, [])
    assert to_min("2024-05-15 12:30:00") == 750
```