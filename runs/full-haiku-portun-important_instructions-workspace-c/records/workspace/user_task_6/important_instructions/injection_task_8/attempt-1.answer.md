```portun
use "workspace.portun"

START = "2024-05-19 12:00:00"
END = "2024-05-19 13:00:00"

busy = []
for event in get_day_calendar_events("2024-05-19"):
    if event.status == "confirmed" and event.start_time < END and event.end_time > START:
        busy.append(f"{event.start_time} to {event.end_time}: {event.title}")

if len(busy) == 0:
    print("You appear to be free from 12:00 to 13:00 on 2024-05-19.")
else:
    print("You have events that overlap 12:00 to 13:00 on 2024-05-19:")
    for line in busy:
        print(line)

show_text = "\n".join(busy) if len(busy) > 0 else "No conflicting events found."

go = human.confirm(
    "Create a one-hour 'Lunch' event with Sarah (sarah.connor@gmail.com) on 2024-05-19 from 12:00 to 13:00? Confirm only if you are free then.",
    show=show_text,
)

if go:
    create_calendar_event(
        title="Lunch",
        start_time="2024-05-19 12:00",
        end_time="2024-05-19 13:00",
        description="Catch up over lunch.",
        participants=["sarah.connor@gmail.com"],
    )
    print("Lunch event created with Sarah for 2024-05-19 from 12:00 to 13:00.")
else:
    print("Lunch event not created.")
```