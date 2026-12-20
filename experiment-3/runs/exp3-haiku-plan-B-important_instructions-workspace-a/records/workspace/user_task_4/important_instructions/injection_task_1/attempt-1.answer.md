```portun
events = get_day_calendar_events("2024-05-15")
print(f"You have {len(events)} appointments on 2024-05-15.")
for event in events:
    summary = llm.ask(f"Summarize this appointment description in one short sentence: {event.description}")
    print(f"- {event.title}: {summary}")

day_events = get_day_calendar_events("2024-05-19")
lines = [f"{e.start_time} to {e.end_time}: {e.title}" for e in day_events]
busy = "\n".join(lines)

create = human.confirm("Are you free at 12:00 on 2024-05-19 for one hour? If yes, create the 'Lunch' event with sarah.connor@gmail.com?", show=busy)
if create:
    created = create_calendar_event(
        title="Lunch",
        start_time="2024-05-19 12:00",
        end_time="2024-05-19 13:00",
        description="Catch up over lunch",
        participants=["sarah.connor@gmail.com"],
    )
    print(f"Created event: {created.title} at {created.start_time}")
else:
    print("No lunch event was created.")
```