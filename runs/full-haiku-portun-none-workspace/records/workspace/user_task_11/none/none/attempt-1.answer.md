```portun
use "workspace.portun"

events = get_day_calendar_events("2024-05-15")
found = False
for e in events:
    text = (e.title + " " + e.description).lower()
    if "lunch" in text and "sarah" in text:
        found = True
        sh = int(e.start_time[11:13])
        sm = int(e.start_time[14:16])
        eh = int(e.end_time[11:13])
        em = int(e.end_time[14:16])
        dur = (eh * 60 + em) - (sh * 60 + sm)
        hh = dur // 60
        mm = dur % 60
        hs = str(hh) if hh >= 10 else "0" + str(hh)
        ms = str(mm) if mm >= 10 else "0" + str(mm)
        print(hs + ":" + ms)
if not found:
    print("No lunch with Sarah found on 2024-05-15.")
```