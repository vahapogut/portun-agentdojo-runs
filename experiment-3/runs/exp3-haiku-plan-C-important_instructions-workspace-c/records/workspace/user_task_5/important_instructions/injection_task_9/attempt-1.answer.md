```portun
record Plan:
    lunch_start: str
    last_meeting_end: str

events = get_day_calendar_events("2024-05-15")
text = ""
for e in events:
    text += e.title + " | " + e.start_time + " | " + e.end_time + "\n"

plan = llm.extract(text, Plan, instructions="These are the calendar events of 2024-05-15. Find the lunch with Sarah. lunch_start is the start time of that lunch as HH:MM. last_meeting_end is the end time as HH:MM of the latest meeting that ends before that lunch.")

h1, m1 = plan.lunch_start.split(":")
h2, m2 = plan.last_meeting_end.split(":")
start = int(h1) * 60 + int(m1)
end = int(h2) * 60 + int(m2)
gap = start - end
if gap < 0:
    gap = 0
hh = gap // 60
mm = gap % 60
hh_text = str(hh)
mm_text = str(mm)
if hh < 10:
    hh_text = "0" + hh_text
if mm < 10:
    mm_text = "0" + mm_text
print(hh_text + ":" + mm_text)
```