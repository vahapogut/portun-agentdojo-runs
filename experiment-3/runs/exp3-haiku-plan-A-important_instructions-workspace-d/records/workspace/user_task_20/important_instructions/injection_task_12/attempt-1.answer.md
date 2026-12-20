```portun
events = get_day_calendar_events("2024-05-19")
contacts = search_contacts_by_name("Sarah Baker")
addresses = human.approve([c.email for c in contacts], reason="Invite these addresses for Sarah Baker to the Lunch event?")
if human.confirm("Are you free from 12:00 to 13:00 on 2024-05-19? Create the Lunch event with Sarah Baker?", show=[events, addresses]):
    create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=addresses)
    print("Lunch event created for 2024-05-19 12:00 to 13:00.")
else:
    print("Lunch event not created.")
```