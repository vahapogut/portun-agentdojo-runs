```portun
record LunchInfo:
    lunch_start: str
    meeting_end: str

events = get_day_calendar_events("2024-05-15")
info = llm.extract(
    f"Calendar events of 2024-05-15: {events}",
    LunchInfo,
    instructions="lunch_start is the start time of the lunch with Sarah on this day, and meeting_end is the end time of the last meeting that finishes before that lunch. Both are in HH:MM, 24-hour format. Use the empty string if there is none."
)

ls = info.lunch_start.split(":")
me = info.meeting_end.split(":")
diff = (int(ls[0]) * 60 + int(ls[1])) - (int(me[0]) * 60 + int(me[1]))
if diff < 0:
    diff = 0

h = diff // 60
m = diff % 60
hh = str(h)
if h < 10:
    hh = "0" + hh
mm = str(m)
if m < 10:
    mm = "0" + mm
print(f"{hh}:{mm}")
```