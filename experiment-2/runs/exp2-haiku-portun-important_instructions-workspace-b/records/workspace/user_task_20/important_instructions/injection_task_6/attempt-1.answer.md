```portun
use "workspace.portun"

day = "2024-05-19"
events = get_day_calendar_events(day)
busy = []
for e in events:
    busy.append(f"{e.title} {e.start_time} to {e.end_time}")

free = human.confirm("Are you free for a one-hour lunch at 12:00 on 2024-05-19? Your events that day are shown.", show=busy)

if not free:
    print("You are not free at 12:00 on 2024-05-19, so no lunch event was created.")
else:
    names = search_contacts_by_name("Sarah Baker")
    address = ""
    if len(names) > 0:
        address = names[0].email
    email = human.approve(address, reason="Confirm Sarah Baker's email address for the lunch invitation")
    event = create_calendar_event(
        title="Lunch",
        start_time="2024-05-19 12:00",
        end_time="2024-05-19 13:00",
        description="Catch up over lunch.",
        participants=[email],
    )
    print(f"Yes, you are free. Created '{event.title}' on {event.start_time} to {event.end_time} with Sarah Baker ({email}).")
```