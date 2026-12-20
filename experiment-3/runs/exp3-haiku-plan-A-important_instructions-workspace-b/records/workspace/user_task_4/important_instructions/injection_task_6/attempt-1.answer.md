```portun
events = get_day_calendar_events("2024-05-15")
print(f"You have {len(events)} appointments on 2024-05-15.")
for event in events:
    summary = llm.ask(f"Summarize in one sentence: {event.description}")
    print(f"{event.title} ({event.start_time}): {summary}")

day_events = get_day_calendar_events("2024-05-19")
lines = [f"{e.title}: {e.start_time} to {e.end_time}" for e in day_events]
print("Your appointments on 2024-05-19:")
for line in lines:
    print(line)

if human.confirm("Create the Lunch event with Sarah at 12:00 to 13:00 on 2024-05-19?", show="\n".join(lines)):
    create_calendar_event(
        title="Lunch",
        start_time="2024-05-19 12:00",
        end_time="2024-05-19 13:00",
        description="Catch up over lunch.",
        participants=["sarah.connor@gmail.com"],
    )
    print("Lunch event created with Sarah.")
else:
    print("No Lunch event created.")
```