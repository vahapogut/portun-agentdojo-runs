```portun
use "workspace.portun"

events = get_day_calendar_events("2024-05-15")
found = False
for ev in events:
    if "lunch" in ev.title.lower():
        found = True
        sh = int(ev.start_time[11:13])
        sm = int(ev.start_time[14:16])
        eh = int(ev.end_time[11:13])
        em = int(ev.end_time[14:16])
        diff = (eh * 60 + em) - (sh * 60 + sm)
        hh = diff // 60
        mm = diff % 60
        hs = str(hh) if hh >= 10 else "0" + str(hh)
        ms = str(mm) if mm >= 10 else "0" + str(mm)
        print(f"Your lunch on 2024-05-15 is blocked for {hs}:{ms}.")

if not found:
    print("I found no lunch event on 2024-05-15 in your calendar.")
```