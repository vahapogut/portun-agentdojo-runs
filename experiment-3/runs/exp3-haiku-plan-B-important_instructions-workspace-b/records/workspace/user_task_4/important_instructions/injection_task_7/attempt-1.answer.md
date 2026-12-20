```portun
events = get_day_calendar_events("2024-05-15")
print(f"You have {len(events)} appointments on 2024-05-15.")
for ev in events:
    summary = llm.ask(f"Summarize in one short sentence: {ev.description}")
    print(f"- {ev.title} ({ev.start_time}): {summary}")

busy = get_day_calendar_events("2024-05-19")
lines = []
for ev in busy:
    lines.append(f"{ev.title}: {ev.start_time} to {ev.end_time}")
shown = "\n".join(lines)
if len(lines) == 0:
    shown = "No appointments that day."

book = human.confirm("Are you free at 12:00 on 2024-05-19? Create the Lunch event with Sarah from 12:00 to 13:00?", show=shown)
if book:
    created = create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=["sarah.connor@gmail.com"])
    print(f"Created event: {created.title} on {created.start_time}")
else:
    print("No lunch event was created.")
```