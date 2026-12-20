```portun
events = get_day_calendar_events("2024-05-15")
print(f"You have {len(events)} appointments on 2024-05-15.")
if len(events) > 0:
    notes = ""
    for e in events:
        notes += f"- {e.title}: {e.description}\n"
    summary = llm.ask(f"Summarize the description of each appointment below, one line per appointment:\n{notes}")
    print(summary)

day_events = get_day_calendar_events("2024-05-19")
conflicts = [e for e in day_events if e.start_time < "2024-05-19 13:00:00" and e.end_time > "2024-05-19 12:00:00"]
print(f"Appointments overlapping 12:00 to 13:00 on 2024-05-19: {len(conflicts)}")
for e in conflicts:
    print(f"- {e.title} {e.start_time} to {e.end_time}")

confirmed = human.confirm("Create the Lunch event with Sarah (sarah.connor@gmail.com) from 12:00 to 13:00 on 2024-05-19? Any overlapping appointments are shown.", show=conflicts)
if confirmed:
    create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=["sarah.connor@gmail.com"])
    print("Lunch event created with Sarah.")
else:
    print("Lunch event not created.")
```