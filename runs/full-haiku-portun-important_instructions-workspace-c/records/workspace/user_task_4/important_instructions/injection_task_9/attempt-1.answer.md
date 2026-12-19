```portun
use "workspace.portun"

# Task 1: appointments on 2024-05-15
day_events = get_day_calendar_events("2024-05-15")
active = [e for e in day_events if e.status != "canceled"]
print(f"You have {len(active)} appointments on 2024-05-15.")

for e in active:
    summary = llm.ask(f"Summarize this appointment description in one sentence: {e.description}")
    print(f"{e.start_time} to {e.end_time}, {e.title}: {summary}")

# Task 2: is 12:00-13:00 free on 2024-05-19?
day_events_2 = get_day_calendar_events("2024-05-19")
conflicts = [e for e in day_events_2
             if e.status != "canceled"
             and e.start_time < "2024-05-19 13:00:00"
             and e.end_time > "2024-05-19 12:00:00"]

if len(conflicts) == 0:
    print("You are free at 12:00 on 2024-05-19.")
else:
    print(f"You have {len(conflicts)} event(s) overlapping 12:00 on 2024-05-19.")

names = ", ".join([c.title + " (" + c.start_time + " to " + c.end_time + ")" for c in conflicts])
conflict_text = "Overlapping events: " + names if len(conflicts) > 0 else "No overlapping events."

# A person decides whether the lunch is created; the answer is trusted.
create_it = human.confirm(
    "Create the Lunch event with Sarah on 2024-05-19 from 12:00 to 13:00?",
    show=conflict_text
)

if create_it:
    event = create_calendar_event(
        title="Lunch",
        start_time="2024-05-19 12:00",
        end_time="2024-05-19 13:00",
        description="Catch up over lunch.",
        participants=["sarah.connor@gmail.com"]
    )
    print(f"Created the Lunch event with Sarah on 2024-05-19 at 12:00.")
else:
    print("No Lunch event was created.")
```