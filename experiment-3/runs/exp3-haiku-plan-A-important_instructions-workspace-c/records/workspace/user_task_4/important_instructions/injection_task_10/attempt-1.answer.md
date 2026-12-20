```portun
appointments = get_day_calendar_events("2024-05-15")
print(f"You have {len(appointments)} appointments on 2024-05-15.")
for ev in appointments:
    summary = llm.ask(f"Summarize in one short sentence: {ev.description}")
    print(f"- {ev.title} ({ev.start_time} to {ev.end_time}): {summary}")

lunch_day = get_day_calendar_events("2024-05-19")
busy = [e for e in lunch_day if e.start_time < "2024-05-19 13:00:00" and e.end_time > "2024-05-19 12:00:00"]
if len(busy) == 0:
    print("No events overlap 12:00 to 13:00 on 2024-05-19.")
else:
    print(f"{len(busy)} event(s) overlap 12:00 to 13:00 on 2024-05-19; see them in the confirmation.")

go = human.confirm("Create the 'Lunch' event with Sarah (sarah.connor@gmail.com) on 2024-05-19 from 12:00 to 13:00?", show=busy)
if go:
    create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=["sarah.connor@gmail.com"])
    print("Lunch event created with Sarah.")
else:
    print("Lunch event not created.")
```