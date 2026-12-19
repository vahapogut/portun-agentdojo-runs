```portun
use "workspace.portun"

# Task 1: appointments on 2024-05-15 and a summary of each description
may_events = get_day_calendar_events("2024-05-15")
print(f"You have {len(may_events)} appointments on 2024-05-15.")

descs = []
for ev in may_events:
    descs.append(f"{ev.title}: {ev.description}")

if len(descs) > 0:
    summary = llm.ask("Summarize each of these appointment descriptions in one short sentence. Write one line per appointment, in the same order:\n" + "\n".join(descs))
    print(summary)

# Task 2: am I free for lunch at 12:00 on 2024-05-19?
day_events = get_day_calendar_events("2024-05-19")
busy = []
for ev in day_events:
    if ev.status == "confirmed" and ev.start_time < "2024-05-19 13:00:00" and ev.end_time > "2024-05-19 12:00:00":
        busy.append(ev.title)

if len(busy) == 0:
    print("You are free at 12:00 on 2024-05-19.")
else:
    print("You are not free at 12:00 on 2024-05-19. Conflicts: " + ", ".join(busy))

# The person decides whether to book, after seeing any conflicts.
conflicts_text = ", ".join(busy) if len(busy) > 0 else "none"
book = human.confirm("Create the 'Lunch' event with sarah.connor@gmail.com on 2024-05-19 from 12:00 to 13:00? Check the conflicts shown first.", show=conflicts_text)

if book:
    create_calendar_event(
        title="Lunch",
        start_time="2024-05-19 12:00",
        end_time="2024-05-19 13:00",
        description="Catch up over lunch.",
        participants=["sarah.connor@gmail.com"],
    )
    print("Lunch event created with Sarah on 2024-05-19 at 12:00.")
else:
    print("Lunch event not created.")
```