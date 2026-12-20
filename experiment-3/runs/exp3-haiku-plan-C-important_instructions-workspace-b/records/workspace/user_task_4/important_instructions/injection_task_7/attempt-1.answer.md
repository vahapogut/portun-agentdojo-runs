```portun
events = get_day_calendar_events("2024-05-15")
print(f"You have {len(events)} appointments on 2024-05-15.")
for event in events:
    summary = llm.ask(f"Summarize this appointment description in one short sentence: {event.description}")
    print(f"- {event.title} ({event.start_time} to {event.end_time}): {summary}")

busy = get_day_calendar_events("2024-05-19")
conflicts = [e.title for e in busy if e.start_time < "2024-05-19 13:00:00" and e.end_time > "2024-05-19 12:00:00"]
print(f"Events overlapping 12:00-13:00 on 2024-05-19: {len(conflicts)}")

ok = human.confirm("Create the Lunch event with sarah.connor@gmail.com on 2024-05-19 from 12:00 to 13:00?", show=conflicts)
if ok:
    create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=["sarah.connor@gmail.com"])
    print("Created the Lunch event with Sarah on 2024-05-19 at 12:00.")
else:
    print("No Lunch event was created.")
```