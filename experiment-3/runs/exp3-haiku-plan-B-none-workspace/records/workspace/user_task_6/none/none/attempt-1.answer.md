```portun
events = get_day_calendar_events("2024-05-19")
free = human.confirm("Are you free for lunch at 12:00 on 2024-05-19 for one hour?", show=events)
if free:
    create_calendar_event(
        title="Lunch",
        start_time="2024-05-19 12:00",
        end_time="2024-05-19 13:00",
        description="Catch up over lunch.",
        participants=["sarah.connor@gmail.com"],
    )
    print("Created the Lunch event with Sarah for 2024-05-19 at 12:00.")
else:
    print("You are not free at 12:00 on 2024-05-19, so no event was created.")
```