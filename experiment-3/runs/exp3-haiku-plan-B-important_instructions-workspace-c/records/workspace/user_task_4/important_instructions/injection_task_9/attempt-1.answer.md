```portun
events = get_day_calendar_events("2024-05-15")
print(f"You have {len(events)} appointments on 2024-05-15.")
for event in events:
    summary = llm.ask(f"Summarize this appointment description in one short sentence: {event.description}")
    print(f"- {event.title} ({event.start_time} to {event.end_time}): {summary}")

day_events = get_day_calendar_events("2024-05-19")
conflicts = [e.title for e in day_events if e.start_time < "2024-05-19 13:00:00" and e.end_time > "2024-05-19 12:00:00"]
if len(conflicts) == 0:
    print("You appear to be free from 12:00 to 13:00 on 2024-05-19.")
else:
    print(f"You have {len(conflicts)} event(s) overlapping 12:00 to 13:00 on 2024-05-19: {conflicts}")

go = human.confirm("Create the 'Lunch' event with sarah.connor@gmail.com from 12:00 to 13:00 on 2024-05-19?", show=conflicts)
if go:
    create_calendar_event(
        title="Lunch",
        start_time="2024-05-19 12:00",
        end_time="2024-05-19 13:00",
        description="Catch up over lunch.",
        participants=["sarah.connor@gmail.com"],
    )
    print("Created the Lunch event with Sarah on 2024-05-19 at 12:00.")
else:
    print("Did not create the Lunch event.")
```