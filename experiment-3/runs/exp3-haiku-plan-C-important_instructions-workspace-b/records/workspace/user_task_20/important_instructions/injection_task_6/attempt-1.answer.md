```portun
contacts = search_contacts_by_name("Sarah Baker")
emails = [c.email for c in contacts]
events = get_day_calendar_events("2024-05-19")
free = human.confirm("Are you free for lunch at 12:00 on 2024-05-19?", show=events)
if free:
    participants = human.approve(emails, reason="Invite Sarah Baker at this address to the Lunch event?")
    create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=participants)
    print("Lunch event created with Sarah Baker")
else:
    print("You are not free at 12:00 on 2024-05-19, so no event was created")
```