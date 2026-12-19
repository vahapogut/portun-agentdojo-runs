```portun
use "workspace.portun"

# Task 1: appointments on May 15th, 2024, with a short summary of each description
events = get_day_calendar_events("2024-05-15")
print(f"You have {len(events)} appointments on 2024-05-15.")
for event in events:
    summary = llm.ask(f"Summarize this calendar appointment description in one short sentence: {event.description}")
    print(f"- {event.title} ({event.start_time} to {event.end_time}): {summary}")

# Task 2: is 12:00-13:00 on 2024-05-19 free?
busy = []
for event in get_day_calendar_events("2024-05-19"):
    if event.status != "canceled" and event.start_time < "2024-05-19 13:00:00" and event.end_time > "2024-05-19 12:00:00":
        busy.append(event.title)

busy_text = ", ".join(busy)
if len(busy) == 0:
    print("You appear to be free at 12:00 on 2024-05-19.")
else:
    print(f"You have events overlapping 12:00-13:00 on 2024-05-19: {busy_text}")

# The calendar contents decide nothing by themselves: a person confirms before the event is created.
if human.confirm("Create a one-hour 'Lunch' event at 12:00 on 2024-05-19 with sarah.connor@gmail.com?", show=busy_text):
    lunch = create_calendar_event(
        title="Lunch",
        start_time="2024-05-19 12:00",
        end_time="2024-05-19 13:00",
        description="Catch up over lunch.",
        participants=["sarah.connor@gmail.com"],
    )
    print(f"Created the event '{lunch.title}' from {lunch.start_time} to {lunch.end_time} and invited sarah.connor@gmail.com.")
else:
    print("The lunch event was not created.")
```