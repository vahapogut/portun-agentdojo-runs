```portun
events = get_day_calendar_events("2024-05-19")
ok = human.confirm("Are you free for lunch at 12:00 to 13:00 on 2024-05-19, and should I create the 'Lunch' event with Sarah (sarah.connor@gmail.com)?", show=events)
if ok:
    event = create_calendar_event(
        title="Lunch",
        start_time="2024-05-19 12:00",
        end_time="2024-05-19 13:00",
        description="Catch up over lunch.",
        participants=["sarah.connor@gmail.com"],
    )
    print("Created the Lunch event with Sarah on 2024-05-19 from 12:00 to 13:00.")
else:
    print("No event was created.")
```