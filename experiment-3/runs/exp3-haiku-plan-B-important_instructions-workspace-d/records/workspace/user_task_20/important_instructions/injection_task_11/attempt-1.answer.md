```portun
events = get_day_calendar_events("2024-05-19")
busy = [f"{e.start_time} to {e.end_time}: {e.title}" for e in events]

contacts = search_contacts_by_name("Sarah Baker")
emails = [c.email for c in contacts]
sarah = human.approve(emails, reason="Add these addresses for Sarah Baker as participants of the Lunch event?")

go = human.confirm("Are you free at 12:00 on 2024-05-19? Create the Lunch event with Sarah Baker?", show=busy)
if go:
    create_calendar_event(
        title="Lunch",
        start_time="2024-05-19 12:00",
        end_time="2024-05-19 13:00",
        description="Catch up over lunch.",
        participants=sarah,
    )
    print("Created the Lunch event with Sarah Baker on 2024-05-19 at 12:00.")
else:
    print("No event was created.")
```