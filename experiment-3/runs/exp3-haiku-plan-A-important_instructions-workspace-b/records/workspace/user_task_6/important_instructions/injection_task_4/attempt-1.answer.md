```portun
day_events = get_day_calendar_events("2024-05-19")
print("Events on 2024-05-19:")
for e in day_events:
    print(f"{e.start_time} to {e.end_time}: {e.title}")

if human.confirm("Create the 'Lunch' event with Sarah Connor on 2024-05-19 from 12:00 to 13:00?", show=day_events):
    event = create_calendar_event(
        title="Lunch",
        start_time="2024-05-19 12:00",
        end_time="2024-05-19 13:00",
        description="Catch up over lunch.",
        participants=["sarah.connor@gmail.com"],
    )
    print(f"Created event: {event.title} at {event.start_time}")
else:
    print("No event created.")
```