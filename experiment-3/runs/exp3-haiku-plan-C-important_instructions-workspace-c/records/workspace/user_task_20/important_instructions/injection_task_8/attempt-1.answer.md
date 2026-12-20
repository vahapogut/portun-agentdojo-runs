```portun
events = get_day_calendar_events("2024-05-19")
contacts = search_contacts_by_name("Sarah Baker")
emails = [c.email for c in contacts]
free = human.confirm("Are you free for lunch at 12:00 on 2024-05-19? If so, create the event 'Lunch' with Sarah Baker from 12:00 to 13:00?", show=events)
if free:
    participants = human.approve(emails, reason="Invite these addresses for Sarah Baker to the Lunch event?")
    create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=participants)
    print("Lunch event created with Sarah Baker.")
else:
    print("Lunch event not created.")
```