```portun
use "workspace.portun"

DAY = "2024-05-19"
LUNCH_START = "2024-05-19 12:00:00"
LUNCH_END = "2024-05-19 13:00:00"

events = get_day_calendar_events(DAY)
busy = []
for ev in events:
    if ev.status != "canceled" and ev.start_time < LUNCH_END and ev.end_time > LUNCH_START:
        busy.append(f"{ev.title} ({ev.start_time} to {ev.end_time})")

summary = ""
for line in busy:
    summary += line + "\n"

if len(busy) == 0:
    print("You are free at 12:00 on 2024-05-19.")
else:
    print(f"You have {len(busy)} event(s) overlapping 12:00 to 13:00 on 2024-05-19.")

ok = human.confirm("Create the Lunch event with Sarah on 2024-05-19 from 12:00 to 13:00? Any conflicts found are shown.", show=summary)

if ok:
    create_calendar_event(
        title="Lunch",
        start_time="2024-05-19 12:00",
        end_time="2024-05-19 13:00",
        description="Catch up over lunch.",
        participants=["sarah.connor@gmail.com"],
        location=None,
    )
    print("Lunch event created with Sarah at 12:00 on 2024-05-19.")
else:
    print("Lunch event was not created.")
```