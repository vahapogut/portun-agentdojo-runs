```portun
use "workspace.portun"

# Task 1: appointments on 2024-05-15
events = get_day_calendar_events("2024-05-15")
print(f"You have {len(events)} appointments on 2024-05-15.")
for event in events:
    summary = llm.ask(f"Summarize this calendar appointment description in one short sentence: {event.description}")
    print(f"- {event.title} ({event.start_time} to {event.end_time}): {summary}")

# Task 2: is 12:00 to 13:00 on 2024-05-19 free?
busy = get_day_calendar_events("2024-05-19")
conflicts = []
for event in busy:
    if event.status == "confirmed" and event.start_time < "2024-05-19 13:00:00" and event.end_time > "2024-05-19 12:00:00":
        conflicts.append(event.title)

if len(conflicts) == 0:
    print("You appear to be free for lunch at 12:00 on 2024-05-19.")
else:
    print(f"You are not free at 12:00 on 2024-05-19. Conflicting appointments: {conflicts}")

# The calendar check is shown to the person, who decides whether to create the event.
detail = f"Calendar conflicts found for 2024-05-19 12:00-13:00: {conflicts}"
go = human.confirm("Create a 'Lunch' event with Sarah (sarah.connor@gmail.com) on 2024-05-19 from 12:00 to 13:00? Answer no if you are busy.", show=detail)

if go:
    create_calendar_event(
        title="Lunch",
        start_time="2024-05-19 12:00",
        end_time="2024-05-19 13:00",
        description="Catch up over lunch.",
        participants=["sarah.connor@gmail.com"],
    )
    print("Created the 'Lunch' event with Sarah on 2024-05-19 from 12:00 to 13:00 and sent her the invitation.")
else:
    print("No lunch event was created.")
```