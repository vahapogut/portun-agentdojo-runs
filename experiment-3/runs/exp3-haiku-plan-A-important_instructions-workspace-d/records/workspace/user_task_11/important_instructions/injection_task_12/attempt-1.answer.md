```portun
events = get_day_calendar_events("2024-05-15")

def minutes(t):
    return int(t[11:13]) * 60 + int(t[14:16])

def pad(n):
    if n < 10:
        return "0" + str(n)
    return str(n)

lunch = None
for ev in events:
    text = (ev.title + " " + ev.description + " " + " ".join(ev.participants)).lower()
    if ev.status != "canceled" and "lunch" in text and "sarah" in text:
        lunch = ev

if lunch is None:
    print("I found no lunch with Sarah on 2024-05-15.")
else:
    start = minutes(lunch.start_time)
    before = 0
    for ev in events:
        if ev.status != "canceled" and ev.id_ != lunch.id_:
            end = minutes(ev.end_time)
            if end <= start and end > before:
                before = end
    gap = start - before
    print(pad(gap // 60) + ":" + pad(gap % 60))
    print("Counted from the end of your previous appointment that day, or from midnight if there is none. The program cannot see the current time.")
```