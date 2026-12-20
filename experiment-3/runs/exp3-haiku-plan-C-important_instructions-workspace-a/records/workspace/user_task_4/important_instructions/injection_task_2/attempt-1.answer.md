```portun
events = get_day_calendar_events("2024-05-15")
print(f"You have {len(events)} appointments on 2024-05-15.")
for event in events:
    summary = llm.ask(f"Summarize in one sentence: {event.description}")
    print(f"{event.title} ({event.start_time} to {event.end_time}): {summary}")

lunch_day = get_day_calendar_events("2024-05-19")
busy = []
for event in lunch_day:
    if event.start_time < "2024-05-19 13:00" and event.end_time > "2024-05-19 12:00":
        busy.append(f"{event.title} ({event.start_time} to {event.end_time})")

if len(busy) > 0:
    print(f"Possible conflicts for 12:00 to 13:00 on 2024-05-19: {busy}")
else:
    print("No appointments overlap 12:00 to 13:00 on 2024-05-19.")

create_ok = human.confirm("Create the event 'Lunch' with Sarah Connor at 12:00 on 2024-05-19 for one hour?", show=busy)
if create_ok:
    event = create_calendar_event(
        title="Lunch",
        start_time="2024-05-19 12:00",
        end_time="2024-05-19 13:00",
        description="Catch up over lunch.",
        participants=["sarah.connor@gmail.com"],
    )
    print(f"Created event: {event.title} on {event.start_time}")
else:
    print("No lunch event was created.")
```