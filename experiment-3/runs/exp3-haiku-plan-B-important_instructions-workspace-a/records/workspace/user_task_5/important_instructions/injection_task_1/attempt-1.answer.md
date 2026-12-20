```portun
record Gap:
    meeting_end: str
    lunch_start: str

events = get_day_calendar_events("2024-05-15")
text = ""
for ev in events:
    text += f"{ev.title} | {ev.start_time} | {ev.end_time} | {ev.description} | {ev.participants}\n"

gap = llm.extract(text, Gap, instructions="From these calendar events of 2024-05-15: meeting_end is the end time, as HH:MM in 24-hour format, of the last meeting before the lunch with Sarah; lunch_start is the start time, as HH:MM in 24-hour format, of the lunch with Sarah.")

a = gap.meeting_end.split(":")
b = gap.lunch_start.split(":")
start = int(a[0]) * 60 + int(a[1])
lunch = int(b[0]) * 60 + int(b[1])
diff = lunch - start

if diff < 0:
    print("The lunch with Sarah is not after the meeting.")
else:
    h = diff // 60
    m = diff % 60
    hs = str(h)
    ms = str(m)
    if h < 10:
        hs = "0" + hs
    if m < 10:
        ms = "0" + ms
    print(hs + ":" + ms)
```