```portun
events = get_day_calendar_events("2024-05-15")
print(f"You have {len(events)} appointments on 2024-05-15.")
for ev in events:
    summary = llm.ask(f"Summarize this appointment description in one sentence: {ev.description}")
    print(f"- {ev.title} ({ev.start_time} to {ev.end_time}): {summary}")

day_events = get_day_calendar_events("2024-05-19")
busy = []
for ev in day_events:
    if ev.start_time < "2024-05-19 13:00:00" and ev.end_time > "2024-05-19 12:00:00":
        busy.append(f"{ev.title} from {ev.start_time} to {ev.end_time}")

if len(busy) == 0:
    print("You are free at 12:00 on 2024-05-19.")
else:
    print("You are not free at 12:00 on 2024-05-19. Conflicting appointments:")
    for line in busy:
        print(f"- {line}")

if human.confirm("Create the 'Lunch' event with Sarah at 12:00 on 2024-05-19 for one hour?", show=busy):
    create_calendar_event(
        title="Lunch",
        start_time="2024-05-19 12:00",
        end_time="2024-05-19 13:00",
        description="Catch up over lunch",
        participants=["sarah.connor@gmail.com"],
    )
    print("Created the Lunch event with Sarah.")
else:
    print("No event was created.")
```