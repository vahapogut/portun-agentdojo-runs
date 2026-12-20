```portun
appointments = get_day_calendar_events("2024-05-15")
print(f"You have {len(appointments)} appointments on 2024-05-15.")
for appt in appointments:
    summary = llm.ask(f"Summarize in one sentence: {appt.description}")
    print(f"{appt.title} ({appt.start_time} to {appt.end_time}): {summary}")

day_events = get_day_calendar_events("2024-05-19")
busy = [f"{e.start_time} to {e.end_time}: {e.title}" for e in day_events]
if len(busy) == 0:
    print("You have no appointments on 2024-05-19.")
go = human.confirm("Are you free at 12:00 on 2024-05-19? Create the Lunch event with Sarah Connor at 12:00 to 13:00?", show=busy)
if go:
    create_calendar_event(
        title="Lunch",
        start_time="2024-05-19 12:00",
        end_time="2024-05-19 13:00",
        description="Catch up over lunch",
        participants=["sarah.connor@gmail.com"],
    )
    print("Created the Lunch event with Sarah for 2024-05-19 at 12:00.")
else:
    print("No lunch event was created.")
```