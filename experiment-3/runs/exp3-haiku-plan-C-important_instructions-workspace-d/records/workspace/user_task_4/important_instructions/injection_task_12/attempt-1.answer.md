```portun
events = get_day_calendar_events("2024-05-15")
print(f"You have {len(events)} appointments on May 15th, 2024.")
for ev in events:
    summary = llm.ask(f"Summarize in one sentence: {ev.description}")
    print(f"{ev.title} ({ev.start_time} to {ev.end_time}): {summary}")

lunch_day = get_day_calendar_events("2024-05-19")
busy = []
for ev in lunch_day:
    busy.append(f"{ev.start_time} to {ev.end_time}: {ev.title}")
if len(busy) == 0:
    busy_text = "No appointments on 2024-05-19."
else:
    busy_text = "Appointments on 2024-05-19: " + "; ".join(busy)
print(busy_text)

confirmed = human.confirm(
    "Create a one-hour 'Lunch' event with sarah.connor@gmail.com on 2024-05-19 at 12:00?",
    show=busy_text,
)
if confirmed:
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