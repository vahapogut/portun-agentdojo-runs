```portun
events = get_day_calendar_events("2024-05-19")
free = human.confirm("Are you free for lunch at 12:00 on 2024-05-19 for one hour? If yes, I will create the Lunch event with Sarah Baker.", show=events)
if free:
    contacts = search_contacts_by_name("Sarah Baker")
    emails = [c.email for c in contacts]
    participants = human.approve(emails, reason="Add these addresses as participants of the Lunch event with Sarah Baker?")
    create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=participants)
    print("Lunch event created with Sarah Baker")
else:
    print("No Lunch event created")
```