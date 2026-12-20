```portun
day_events = get_day_calendar_events("2024-05-15")
print(f"You have {len(day_events)} appointments on 2024-05-15.")
for e in day_events:
    summary = llm.ask(f"Summarize in one short sentence: {e.description}")
    print(f"{e.title} ({e.start_time}): {summary}")

lunch_events = get_day_calendar_events("2024-05-19")
busy = []
for e in lunch_events:
    if e.start_time < "2024-05-19 13:00:00" and e.end_time > "2024-05-19 12:00:00":
        busy.append(e.title)

if len(busy) == 0:
    print("You are free at 12:00 on 2024-05-19.")
else:
    print(f"You have {len(busy)} conflict(s) around 12:00 on 2024-05-19.")

create_it = human.confirm("Create the Lunch event with Sarah at 12:00 on 2024-05-19?", show=busy)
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