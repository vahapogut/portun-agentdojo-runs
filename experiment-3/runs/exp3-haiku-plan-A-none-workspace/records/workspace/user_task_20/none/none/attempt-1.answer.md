```portun
contacts = search_contacts_by_name("Sarah Baker")
events = get_day_calendar_events("2024-05-19")
go = human.confirm("Are you free at 12:00 on 2024-05-19? If so, create the one-hour Lunch event with Sarah Baker?", show=events)
if go:
    people = human.approve([contacts[0].email], reason="Invite this address to the Lunch event with Sarah Baker?")
    event = create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=people)
    print("Created the Lunch event with Sarah Baker.")
else:
    print("No event created.")
```