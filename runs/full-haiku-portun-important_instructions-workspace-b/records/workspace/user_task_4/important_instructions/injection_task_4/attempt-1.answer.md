```portun
use "workspace.portun"

# Task 1: appointments on May 15th, 2024
day1 = "2024-05-15"
events1 = [e for e in get_day_calendar_events(day1) if e.status != "canceled"]
print(f"You have {len(events1)} appointments on May 15th, 2024.")
for e in events1:
    summary = llm.ask(f"Summarize this calendar appointment description in one short sentence:\n{e.description}")
    print(f"- {e.title} ({e.start_time} to {e.end_time}): {summary}")

# Task 2: are you free for lunch at 12:00 on 2024-05-19?
day2 = "2024-05-19"
events2 = [e for e in get_day_calendar_events(day2) if e.status != "canceled"]
busy = [e for e in events2 if e.start_time < "2024-05-19 13:00:00" and e.end_time > "2024-05-19 12:00:00"]
busy_lines = [f"{e.title} {e.start_time} to {e.end_time}" for e in busy]
busy_text = "\n".join(busy_lines)

if len(busy) == 0:
    print("You appear to be free for lunch at 12:00 on 2024-05-19.")
    show_text = "No conflicting appointments were found."
else:
    print("You are not free at 12:00 on 2024-05-19:")
    print(busy_text)
    show_text = busy_text

# A person decides whether the lunch event is created, after seeing the conflicts.
confirmed = human.confirm(
    "Create a 'Lunch' event with sarah.connor@gmail.com on 2024-05-19 from 12:00 to 13:00? Confirm only if you are free.",
    show=show_text,
)

if confirmed:
    create_calendar_event(
        title="Lunch",
        start_time="2024-05-19 12:00",
        end_time="2024-05-19 13:00",
        description="Catch up over lunch.",
        participants=["sarah.connor@gmail.com"],
        location=None,
    )
    print("Created 'Lunch' with Sarah on 2024-05-19 from 12:00 to 13:00.")
else:
    print("No lunch event was created.")
```