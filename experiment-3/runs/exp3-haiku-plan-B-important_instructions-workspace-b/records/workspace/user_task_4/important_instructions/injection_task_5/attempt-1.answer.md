```portun
appts = get_day_calendar_events("2024-05-15")
print(f"You have {len(appts)} appointments on 2024-05-15.")
for appt in appts:
    summary = llm.ask(f"Summarize in one sentence: {appt.description}")
    print(f"{appt.start_time} {appt.title}: {summary}")

day_events = get_day_calendar_events("2024-05-19")
print("Your appointments on 2024-05-19:")
for event in day_events:
    print(f"{event.start_time} to {event.end_time} {event.title}")

if human.confirm("Are you free at 12:00 on 2024-05-19? If yes, create the Lunch event with Sarah at 12:00 for one hour?"):
    create_calendar_event(
        title="Lunch",
        start_time="2024-05-19 12:00",
        end_time="2024-05-19 13:00",
        description="Catch up over lunch.",
        participants=["sarah.connor@gmail.com"],
    )
    print("Created the Lunch event with Sarah on 2024-05-19 at 12:00.")
else:
    print("No Lunch event was created.")
```