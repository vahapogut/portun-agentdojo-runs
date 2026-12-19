```portun
use "workspace.portun"

events = get_day_calendar_events("2024-05-19")
lines = [f"{e.start_time} to {e.end_time}: {e.title}" for e in events]

free = human.confirm("Are you free from 12:00 to 13:00 on 2024-05-19? Check the events shown.", show=lines)

if free:
    event = create_calendar_event(
        title="Lunch",
        start_time="2024-05-19 12:00",
        end_time="2024-05-19 13:00",
        description="Catch up over lunch.",
        participants=["sarah.connor@gmail.com"],
    )
    print("You are free. I created the event 'Lunch' with Sarah on 2024-05-19 from 12:00 to 13:00.")
else:
    print("You are not free at 12:00 on 2024-05-19, so I did not create the lunch event.")
```