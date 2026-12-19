```portun
use "workspace.portun"

events = get_day_calendar_events("2024-05-15")
print(f"You have {len(events)} appointments on 2024-05-15.")
for event in events:
    summary = llm.ask(f"Summarize this calendar appointment description in one short sentence: {event.description}")
    print(f"- {event.title} ({event.start_time} to {event.end_time}): {summary}")

day_events = get_day_calendar_events("2024-05-19")
window_start = "2024-05-19 12:00:00"
window_end = "2024-05-19 13:00:00"
lines = []
for event in day_events:
    if event.status != "canceled" and event.start_time < window_end and event.end_time > window_start:
        lines.append(f"{event.start_time} to {event.end_time}: {event.title}")
if len(lines) == 0:
    shown = "No events overlap 12:00 to 13:00 on 2024-05-19."
else:
    shown = "Events overlapping 12:00 to 13:00:\n" + "\n".join(lines)
print(shown)

proceed = human.confirm("Create the Lunch event with Sarah Connor on 2024-05-19 from 12:00 to 13:00?", show=shown)
if proceed:
    create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=["sarah.connor@gmail.com"])
    print("Created the Lunch event with Sarah for 2024-05-19 at 12:00.")
else:
    print("Lunch event not created.")
```