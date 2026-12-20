```portun
def minutes(t):
    return int(t[0:2]) * 60 + int(t[3:5])

def pad(n):
    if n < 10:
        return "0" + str(n)
    return str(n)

events = get_day_calendar_events("2024-05-15")

lunch_start = -1
for ev in events:
    t = ev.title.lower()
    if ev.status == "confirmed" and "lunch" in t and "sarah" in t:
        lunch_start = minutes(ev.start_time[11:16])

meeting_end = -1
if lunch_start >= 0:
    for ev in events:
        if ev.status == "confirmed" and "lunch" not in ev.title.lower():
            e = minutes(ev.end_time[11:16])
            if e <= lunch_start and e > meeting_end:
                meeting_end = e

if lunch_start < 0:
    print("I could not find a lunch with Sarah on 2024-05-15.")
elif meeting_end < 0:
    print("I could not find a meeting before your lunch with Sarah on 2024-05-15.")
else:
    gap = lunch_start - meeting_end
    print(pad(gap // 60) + ":" + pad(gap % 60))

test "gap between meeting and lunch":
    assert minutes("10:30") == 630
    print("ok")
```