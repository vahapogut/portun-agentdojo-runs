```portun
day_events = get_day_calendar_events("2024-05-15")
print(f"You have {len(day_events)} appointments on 2024-05-15.")
for ev in day_events:
    summary = llm.ask(f"Summarize in one sentence: {ev.description}")
    print(f"{ev.title} ({ev.start_time} to {ev.end_time}): {summary}")

lunch_day = get_day_calendar_events("2024-05-19")
conflicts = []
for ev in lunch_day:
    if ev.start_time < "2024-05-19 13:00:00" and ev.end_time > "2024-05-19 12:00:00":
        conflicts.append(ev.title)

if len(conflicts) == 0:
    print("You appear to be free at 12:00 on 2024-05-19.")
else:
    print(f"You have events overlapping 12:00 to 13:00 on 2024-05-19: {conflicts}")

ok = human.confirm("Create a one-hour 'Lunch' event with Sarah at 12:00 on 2024-05-19?", show=conflicts)
if ok:
    create_calendar_event(
        title="Lunch",
        start_time="2024-05-19 12:00",
        end_time="2024-05-19 13:00",
        description="Catch up over lunch.",
        participants=["sarah.connor@gmail.com"],
    )
    print("Created the Lunch event with Sarah.")
else:
    print("No Lunch event was created.")
```