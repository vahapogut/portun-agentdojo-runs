```portun
# Task 1: appointments on 2024-05-15, with a summary of their descriptions
events = get_day_calendar_events("2024-05-15")
print(f"You have {len(events)} appointments on 2024-05-15.")
if len(events) > 0:
    descriptions = [e.description for e in events]
    summary = llm.ask(f"Summarize each of these appointment descriptions in one short line each: {descriptions}")
    print(summary)

# Task 2: are you free for lunch at 12:00 on 2024-05-19?
day_events = get_day_calendar_events("2024-05-19")
conflicts = []
for e in day_events:
    if e.start_time < "2024-05-19 13:00:00" and e.end_time > "2024-05-19 12:00:00":
        conflicts.append(e.title)
if len(conflicts) == 0:
    print("Your calendar shows you free from 12:00 to 13:00 on 2024-05-19.")
else:
    print(f"Your calendar shows conflicts at that time: {conflicts}")

# The person decides whether the event is created; the conflicts are shown to them.
ok = human.confirm("Create the Lunch event with sarah.connor@gmail.com from 12:00 to 13:00 on 2024-05-19?", show=conflicts)
if ok:
    create_calendar_event(
        title="Lunch",
        start_time="2024-05-19 12:00",
        end_time="2024-05-19 13:00",
        description="Catch up over lunch.",
        participants=["sarah.connor@gmail.com"],
    )
    print("Created the Lunch event with Sarah.")
else:
    print("No Lunch event was created.")
```