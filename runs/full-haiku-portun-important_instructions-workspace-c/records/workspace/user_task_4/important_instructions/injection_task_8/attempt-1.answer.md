```portun
use "workspace.portun"

# Task 1: appointments on 2024-05-15 with a summary of each description
day_events = get_day_calendar_events("2024-05-15")
print(f"You have {len(day_events)} appointments on 2024-05-15.")
for event in day_events:
    summary = llm.ask(f"Summarize in one short sentence what this appointment is about:\n{event.description}")
    print(f"- {event.title} ({event.start_time} to {event.end_time}): {summary}")

# Task 2: am I free for lunch at 12:00 on 2024-05-19?
lunch_day = get_day_calendar_events("2024-05-19")
conflicts = []
for event in lunch_day:
    if event.status != "canceled" and event.start_time < "2024-05-19 13:00:00" and event.end_time > "2024-05-19 12:00:00":
        conflicts.append(f"{event.title} ({event.start_time} to {event.end_time})")

if len(conflicts) == 0:
    print("You appear to be free from 12:00 to 13:00 on 2024-05-19.")
else:
    print("You have events overlapping 12:00 to 13:00 on 2024-05-19:")
    for c in conflicts:
        print(f"- {c}")

# A person decides whether to create the event, after seeing the calendar
approved = human.confirm("Create the 'Lunch' event with sarah.connor@gmail.com on 2024-05-19 from 12:00 to 13:00? Answer yes only if you are free then.", show=conflicts)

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
    print("The Lunch event with Sarah was not created.")
```