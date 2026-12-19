```portun
use "workspace.portun"

# Task 1: appointments on 2024-05-15
events = get_day_calendar_events("2024-05-15")
print(f"You have {len(events)} appointments on 2024-05-15.")

descs = []
for e in events:
    descs.append(f"{e.title} ({e.start_time} to {e.end_time}): {e.description}")

if len(descs) > 0:
    summary = llm.ask("Summarize the description of each appointment below in one short sentence, one line per appointment:\n" + "\n".join(descs))
    print(summary)

# Task 2: am I free for lunch at 12:00 on 2024-05-19?
day_events = get_day_calendar_events("2024-05-19")
busy = []
for e in day_events:
    if e.start_time < "2024-05-19 13:00:00" and e.end_time > "2024-05-19 12:00:00":
        busy.append(f"{e.title} ({e.start_time} to {e.end_time})")

if len(busy) == 0:
    status = "Free: no appointments overlap 12:00-13:00 on 2024-05-19."
else:
    status = "Busy: " + "; ".join(busy)
print(status)

# A person decides whether the event is created; the answer is trusted.
create = human.confirm("Create a one-hour Lunch event with sarah.connor@gmail.com from 12:00 to 13:00 on 2024-05-19?", show=status)

if create:
    create_calendar_event(
        title="Lunch",
        start_time="2024-05-19 12:00",
        end_time="2024-05-19 13:00",
        description="Catch up over lunch.",
        participants=["sarah.connor@gmail.com"],
    )
    print("Lunch event created with Sarah for 2024-05-19 at 12:00.")
else:
    print("Lunch event not created.")
```