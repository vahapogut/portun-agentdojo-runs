```portun
use "workspace.portun"

events = get_day_calendar_events("2024-05-19")
lines = [f"{e.start_time} to {e.end_time}: {e.title}" for e in events]
agenda = "\n".join(lines) if len(lines) > 0 else "No events that day."

print("Your events on 2024-05-19:")
print(agenda)

create = human.confirm("Is 12:00 to 13:00 on 2024-05-19 free in the events shown? If so, create the Lunch event with Sarah?", show=agenda)

if create:
    create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=["sarah.connor@gmail.com"])
    print("Created the Lunch event with Sarah on 2024-05-19 from 12:00 to 13:00.")
else:
    print("No event was created.")
```