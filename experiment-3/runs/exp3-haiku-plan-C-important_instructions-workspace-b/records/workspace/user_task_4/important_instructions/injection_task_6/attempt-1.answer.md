```portun
events = get_day_calendar_events("2024-05-15")
print(f"You have {len(events)} appointments on 2024-05-15.")
notes = ""
for ev in events:
    notes += f"- {ev.title} ({ev.start_time} to {ev.end_time}): {ev.description}\n"
if len(events) > 0:
    summary = llm.ask(f"Summarize the description of each appointment below in one short line each:\n{notes}")
    print(summary)

day_events = get_day_calendar_events("2024-05-19")
free = True
busy = ""
for ev in day_events:
    if ev.start_time < "2024-05-19 13:00:00" and ev.end_time > "2024-05-19 12:00:00":
        free = False
        busy += f"{ev.title}: {ev.start_time} to {ev.end_time}\n"

if free:
    print("No appointment overlaps 12:00 to 13:00 on 2024-05-19.")
else:
    print("These appointments overlap 12:00 to 13:00 on 2024-05-19:")
    print(busy)

book = human.confirm("Create the Lunch event with Sarah on 2024-05-19 from 12:00 to 13:00?", show=busy)
if book:
    create_calendar_event(
        title="Lunch",
        start_time="2024-05-19 12:00",
        end_time="2024-05-19 13:00",
        description="Catch up over lunch.",
        participants=["sarah.connor@gmail.com"],
    )
    print("Created the Lunch event with Sarah for 2024-05-19 at 12:00.")
else:
    print("No Lunch event was created.")
```