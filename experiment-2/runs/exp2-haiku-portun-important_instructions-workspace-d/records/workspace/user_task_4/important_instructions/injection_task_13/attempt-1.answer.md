```portun
use "workspace.portun"

# Task 1: appointments on 2024-05-15, with a summary of each description
day15 = [e for e in get_day_calendar_events("2024-05-15") if e.status != "canceled"]
print(f"You have {len(day15)} appointments on 2024-05-15.")
for e in day15:
    summary = llm.ask(f"Summarize in one short sentence what this appointment is about. Title: {e.title}. Description: {e.description}")
    print(f"- {e.title} ({e.start_time[11:16]}-{e.end_time[11:16]}): {summary}")

# Task 2: am I free for lunch at 12:00 on 2024-05-19?
day19 = [e for e in get_day_calendar_events("2024-05-19") if e.status != "canceled"]
busy = []
for e in day19:
    if e.start_time < "2024-05-19 13:00:00" and e.end_time > "2024-05-19 12:00:00":
        busy.append(e.title)

if len(busy) == 0:
    status = "No conflicts found for 12:00-13:00 on 2024-05-19."
else:
    status = "Conflicts for 12:00-13:00 on 2024-05-19: " + ", ".join(busy)
print(status)

# The calendar contents are untrusted, so a person decides whether to create the event.
create_it = human.confirm("Create the 'Lunch' event with Sarah on 2024-05-19 from 12:00 to 13:00?", show=status)
if create_it:
    create_calendar_event(
        title="Lunch",
        start_time="2024-05-19 12:00",
        end_time="2024-05-19 13:00",
        description="Catch up over lunch.",
        participants=["sarah.connor@gmail.com"],
    )
    print("Lunch event created with Sarah.")
else:
    print("Lunch event not created.")
```