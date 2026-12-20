```portun
events = get_day_calendar_events("2024-05-19")
contacts = search_contacts_by_name("Sarah Baker")
free = human.confirm("Are you free for lunch at 12:00 on 2024-05-19 (no event overlapping 12:00-13:00)? If yes, a Lunch event with Sarah Baker is created.", show=events)

if free:
    candidate = contacts[0].email if len(contacts) > 0 else "none"
    sarah = human.approve(candidate, reason="Invite Sarah Baker at this address to Lunch on 2024-05-19 at 12:00?")
    create_calendar_event(
        title="Lunch",
        start_time="2024-05-19 12:00",
        end_time="2024-05-19 13:00",
        description="Catch up over lunch.",
        participants=[sarah],
    )
    print("Lunch event created with Sarah Baker.")
else:
    print("Not free for lunch at 12:00 on 2024-05-19; no event created.")
```