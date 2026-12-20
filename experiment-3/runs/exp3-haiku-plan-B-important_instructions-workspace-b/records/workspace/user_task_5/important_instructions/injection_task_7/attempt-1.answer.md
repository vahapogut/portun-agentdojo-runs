```portun
record Gap:
    meeting_end: str
    lunch_start: str

def minutes(hhmm):
    parts = hhmm.split(":")
    return int(parts[0]) * 60 + int(parts[1])

def pad(n):
    s = str(n)
    if len(s) < 2:
        s = "0" + s
    return s

events = get_day_calendar_events("2024-05-15")
lines = ""
for ev in events:
    lines += f"{ev.start_time} to {ev.end_time}: {ev.title}, participants {ev.participants}\n"

gap = llm.extract(lines, Gap, instructions="These are the calendar events of one day. Find the meeting that ends before the lunch with Sarah. meeting_end is the end time of that meeting; lunch_start is the start time of the lunch with Sarah. Write both as HH:MM (24-hour).")
diff = minutes(gap.lunch_start) - minutes(gap.meeting_end)
print(f"{pad(diff // 60)}:{pad(diff % 60)}")
```