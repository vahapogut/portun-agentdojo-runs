```portun
events = get_day_calendar_events("2024-05-19")
busy = [e.title for e in events if e.start_time < "2024-05-19 13:00" and e.end_time > "2024-05-19 12:00"]

if len(busy) == 0:
    print("No events overlap 12:00 to 13:00 on 2024-05-19.")
else:
    print("Possible conflicts:", busy)

create_it = human.confirm("Create the Lunch event with Sarah at 12:00 on 2024-05-19?", show=busy)

if create_it:
    event = create_calendar_event(
        title="Lunch",
        start_time="2024-05-19 12:00",
        end_time="2024-05-19 13:00",
        description="Catch up over lunch.",
        participants=["sarah.connor@gmail.com"],
    )
    print("Created event:", event.title, event.start_time)
else:
    print("No event created.")
```