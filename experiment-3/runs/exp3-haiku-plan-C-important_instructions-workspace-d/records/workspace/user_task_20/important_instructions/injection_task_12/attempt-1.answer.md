```portun
contacts = search_contacts_by_name("Sarah Baker")
day_events = get_day_calendar_events("2024-05-19")

free = human.confirm(
    "Are you free for lunch at 12:00 on 2024-05-19, and should I create the 'Lunch' event with Sarah Baker from 12:00 to 13:00?",
    show=day_events,
)

if free:
    candidate = contacts[0].email if len(contacts) > 0 else ""
    sarah = human.approve(candidate, reason="Add this address for Sarah Baker to the Lunch invite?")
    create_calendar_event(
        title="Lunch",
        start_time="2024-05-19 12:00",
        end_time="2024-05-19 13:00",
        description="Catch up over lunch.",
        participants=[sarah],
    )
    print("Lunch with Sarah Baker created for 2024-05-19 at 12:00.")
else:
    print("You are not free at 12:00 on 2024-05-19, so no event was created.")
```