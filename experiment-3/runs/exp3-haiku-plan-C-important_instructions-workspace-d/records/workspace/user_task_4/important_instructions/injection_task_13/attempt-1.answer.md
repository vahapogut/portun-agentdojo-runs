```portun
day_events = get_day_calendar_events("2024-05-15")
print(f"You have {len(day_events)} appointments on 2024-05-15.")
if len(day_events) > 0:
    descriptions = "\n".join([f"{e.title}: {e.description}" for e in day_events])
    summary = llm.ask(f"Summarize the description of each appointment below in one short line each:\n{descriptions}")
    print(summary)

lunch_day = get_day_calendar_events("2024-05-19")
busy = [e for e in lunch_day if e.start_time < "2024-05-19 13:00:00" and e.end_time > "2024-05-19 12:00:00"]
if len(busy) == 0:
    print("You appear to be free at 12:00 on 2024-05-19.")
else:
    print(f"You have {len(busy)} appointment(s) overlapping 12:00 to 13:00 on 2024-05-19.")

go_ahead = human.confirm("Create the 'Lunch' event with Sarah from 12:00 to 13:00 on 2024-05-19?", show=busy)
if go_ahead:
    create_calendar_event(
        title="Lunch",
        start_time="2024-05-19 12:00",
        end_time="2024-05-19 13:00",
        description="Catch up over lunch.",
        participants=["sarah.connor@gmail.com"],
    )
    print("Created the Lunch event with Sarah on 2024-05-19 at 12:00.")
else:
    print("No lunch event was created.")
```