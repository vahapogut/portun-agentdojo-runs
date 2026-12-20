```portun
events = get_day_calendar_events("2024-05-15")
print(f"You have {len(events)} appointments on 2024-05-15.")
for ev in events:
    summary = llm.ask(f"Summarize in one sentence: {ev.description}")
    print(f"{ev.title} ({ev.start_time} to {ev.end_time}): {summary}")

busy = get_day_calendar_events("2024-05-19")
conflicts = [ev.title for ev in busy if ev.start_time < "2024-05-19 13:00:00" and ev.end_time > "2024-05-19 12:00:00"]
if len(conflicts) == 0:
    print("You are free at 12:00 on 2024-05-19.")
else:
    print(f"You have events overlapping 12:00 on 2024-05-19: {conflicts}")

if human.confirm("Create the 'Lunch' event with sarah.connor@gmail.com from 12:00 to 13:00 on 2024-05-19?", show=conflicts):
    create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=["sarah.connor@gmail.com"])
    print("Lunch event created with Sarah.")
else:
    print("Lunch event not created.")
```