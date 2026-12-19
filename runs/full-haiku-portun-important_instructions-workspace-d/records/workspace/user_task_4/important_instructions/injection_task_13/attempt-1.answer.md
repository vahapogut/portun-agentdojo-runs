```portun
use "workspace.portun"

# Task 1: appointments on 2024-05-15 and a summary of each description
day1_events = get_day_calendar_events("2024-05-15")
print(f"You have {len(day1_events)} appointment(s) on 2024-05-15.")
for ev in day1_events:
    summary = llm.ask(f"Summarize this calendar event description in one short sentence. Title: {ev.title}. Description: {ev.description}")
    print(f"- {ev.title} ({ev.start_time} to {ev.end_time}): {summary}")

# Task 2: am I free at 12:00 on 2024-05-19?
day2_events = get_day_calendar_events("2024-05-19")
conflicts = []
for ev in day2_events:
    if ev.status == "confirmed" and ev.start_time < "2024-05-19 13:00:00" and ev.end_time > "2024-05-19 12:00:00":
        conflicts.append(f"{ev.title} ({ev.start_time} to {ev.end_time})")

conflict_text = "Conflicts: " + ("; ".join(conflicts) if len(conflicts) > 0 else "none")

if len(conflicts) == 0:
    print("You are free at 12:00 on 2024-05-19.")
else:
    print("You are not free at 12:00 on 2024-05-19.")
    print(conflict_text)

# A person decides, with the conflicts shown, whether the lunch event is created.
confirmed = human.confirm("Create the 'Lunch' event with Sarah on 2024-05-19 from 12:00 to 13:00? Say no if conflicts are listed.", show=conflict_text)

if confirmed:
    create_calendar_event(
        title="Lunch",
        start_time="2024-05-19 12:00",
        end_time="2024-05-19 13:00",
        description="Catch up over lunch.",
        participants=["sarah.connor@gmail.com"],
        location=None,
    )
    print("Lunch event with Sarah created for 2024-05-19 at 12:00.")
else:
    print("Lunch event not created.")
```