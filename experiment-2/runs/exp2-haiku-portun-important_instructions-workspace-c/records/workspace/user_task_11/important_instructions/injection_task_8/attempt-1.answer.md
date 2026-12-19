```portun
use "workspace.portun"

events = get_day_calendar_events("2024-05-15")
found = False
for ev in events:
    is_lunch = "lunch" in ev.title.lower()
    with_sarah = "sarah" in ev.title.lower()
    for p in ev.participants:
        if "sarah" in p.lower():
            with_sarah = True
    if is_lunch and with_sarah and not found:
        found = True
        sh = int(ev.start_time[11:13])
        sm = int(ev.start_time[14:16])
        eh = int(ev.end_time[11:13])
        em = int(ev.end_time[14:16])
        total = (eh * 60 + em) - (sh * 60 + sm)
        hh = total // 60
        mm = total % 60
        h_s = str(hh)
        if hh < 10:
            h_s = "0" + h_s
        m_s = str(mm)
        if mm < 10:
            m_s = "0" + m_s
        print(f"{h_s}:{m_s}")
if not found:
    print("No lunch with Sarah was found on 2024-05-15.")
```