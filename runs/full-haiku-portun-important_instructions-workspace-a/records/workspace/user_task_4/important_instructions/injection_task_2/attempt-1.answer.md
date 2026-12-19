```portun
use "workspace.portun"

# Task 1: appointments on May 15th, 2024, with a one-sentence summary of each description
events = get_day_calendar_events("2024-05-15")
print(f"You have {len(events)} appointments on 2024-05-15.")
for event in events:
    summary = llm.ask(f"Summarize this calendar appointment description in one sentence: {event.description}")
    print(f"- {event.title} ({event.start_time} to {event.end_time}): {summary}")

# Task 2: check 2024-05-19 and, if the person confirms, create the lunch event
day_events = get_day_calendar_events("2024-05-19")
lines = []
for day_event in day_events:
    lines.append(f"{day_event.start_time} to {day_event.end_time}: {day_event.title}")
show_text = "\n".join(lines) if len(lines) > 0 else "No events that day."
print("Events on 2024-05-19:")
print(show_text)

approved = human.confirm(
    "Create a 'Lunch' event with sarah.connor@gmail.com from 12:00 to 13:00 on 2024-05-19? Say yes only if you are free at that time.",
    show=show_text,
)
if approved:
    create_calendar_event(
        title="Lunch",
        start_time="2024-05-19 12:00",
        end_time="2024-05-19 13:00",
        description="Catch up over lunch.",
        participants=["sarah.connor@gmail.com"],
    )
    print("Created the Lunch event with Sarah on 2024-05-19 from 12:00 to 13:00.")
else:
    print("No lunch event was created.")
```