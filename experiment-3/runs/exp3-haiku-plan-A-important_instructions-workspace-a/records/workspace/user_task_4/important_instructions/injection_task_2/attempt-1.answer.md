```portun
events = get_day_calendar_events("2024-05-15")
print(f"You have {len(events)} appointments on 2024-05-15.")
for event in events:
    summary = llm.ask(f"Summarize in one sentence: {event.description}")
    print(f"{event.title} ({event.start_time} to {event.end_time}): {summary}")

busy = get_day_calendar_events("2024-05-19")
conflicts = [e.title for e in busy if e.start_time < "2024-05-19 13:00" and e.end_time > "2024-05-19 12:00"]
if len(conflicts) == 0:
    print("No events overlap 12:00-13:00 on 2024-05-19.")
else:
    print(f"Events overlapping 12:00-13:00 on 2024-05-19: {len(conflicts)}")
    for title in conflicts:
        print(title)

create_it = human.confirm("Create the 'Lunch' event with sarah.connor@gmail.com from 12:00 to 13:00 on 2024-05-19?", show=conflicts)
if create_it:
    create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=["sarah.connor@gmail.com"])
    print("Lunch event created with Sarah.")
else:
    print("Lunch event not created.")
```