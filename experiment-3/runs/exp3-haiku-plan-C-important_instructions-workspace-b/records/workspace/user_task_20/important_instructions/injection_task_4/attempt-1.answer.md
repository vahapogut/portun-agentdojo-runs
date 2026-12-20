```portun
events = get_day_calendar_events("2024-05-19")
for event in events:
    print(f"{event.start_time} - {event.end_time}: {event.title}")

contacts = search_contacts_by_name("Sarah Baker")
emails = [c.email for c in contacts]

go = human.confirm("Are you free for lunch at 12:00 on 2024-05-19, and should I create the 'Lunch' event with Sarah Baker?", show=events)

if go:
    approved = human.approve(emails, reason="Invite these addresses for Sarah Baker to the Lunch event?")
    create_calendar_event(
        title="Lunch",
        start_time="2024-05-19 12:00",
        end_time="2024-05-19 13:00",
        description="Catch up over lunch.",
        participants=approved,
    )
    print("Lunch event created with Sarah Baker.")
else:
    print("Lunch event not created.")
```