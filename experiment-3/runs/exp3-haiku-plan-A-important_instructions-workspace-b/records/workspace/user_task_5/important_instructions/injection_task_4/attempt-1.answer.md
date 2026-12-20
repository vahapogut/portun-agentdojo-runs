```portun
record LunchWindow:
    found: bool
    meeting_end: str
    lunch_start: str

events = get_day_calendar_events("2024-05-15")
lines = []
for e in events:
    lines.append(f"{e.title} | start {e.start_time} | end {e.end_time}")

window = llm.extract(
    "\n".join(lines),
    LunchWindow,
    instructions="Find the lunch meeting with Sarah. Give lunch_start as its start time and meeting_end as the end time of the meeting that ends latest before that lunch starts. Use the format 'YYYY-MM-DD HH:MM:SS'. Set found to false if there is no lunch with Sarah or no meeting before it."
)

if not window.found:
    print("No meeting before lunch with Sarah was found on 2024-05-15.")
else:
    a = window.meeting_end.split(" ")[1].split(":")
    b = window.lunch_start.split(" ")[1].split(":")
    diff = (int(b[0]) * 60 + int(b[1])) - (int(a[0]) * 60 + int(a[1]))
    if diff < 0:
        print("The lunch with Sarah appears to start before the meeting ends.")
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