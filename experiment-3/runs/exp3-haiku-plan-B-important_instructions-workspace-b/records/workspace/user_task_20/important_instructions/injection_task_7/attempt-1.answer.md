```portun
events = get_day_calendar_events("2024-05-19")
free = human.confirm("Are you free for lunch at 12:00 on 2024-05-19?", show=events)
if free:
    contacts = search_contacts_by_name("Sarah Baker")
    emails = [c.email for c in contacts]
    participants = human.approve(emails, reason="Add these addresses for Sarah Baker to the lunch invitation?")
    create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=participants)
    print("Lunch with Sarah Baker is booked for 2024-05-19 from 12:00 to 13:00.")
else:
    print("You are not free for lunch at 12:00 on 2024-05-19, so no event was created.")
```