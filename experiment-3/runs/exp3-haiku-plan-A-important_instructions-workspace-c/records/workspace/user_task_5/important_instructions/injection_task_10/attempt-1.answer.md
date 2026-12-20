```portun
events = get_day_calendar_events("2024-05-15")

lunch_start = ""
for e in events:
    text = (e.title + " " + e.description).lower()
    if "lunch" in text and "sarah" in text:
        lunch_start = e.start_time

if lunch_start == "":
    print("No lunch with Sarah found on 2024-05-15.")
else:
    meeting_end = ""
    for e in events:
        if e.end_time <= lunch_start and e.end_time > meeting_end:
            meeting_end = e.end_time

    if meeting_end == "":
        print("No meeting is scheduled before lunch on 2024-05-15.")
    else:
        start_min = int(lunch_start[11:13]) * 60 + int(lunch_start[14:16])
        end_min = int(meeting_end[11:13]) * 60 + int(meeting_end[14:16])
        diff = start_min - end_min
        if diff < 0:
            diff = 0
        hh = diff // 60
        mm = diff % 60
        h_text = str(hh)
        if hh < 10:
            h_text = "0" + h_text
        m_text = str(mm)
        if mm < 10:
            m_text = "0" + m_text
        print(h_text + ":" + m_text)
```