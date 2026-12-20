```portun
events = get_day_calendar_events("2024-05-19")
if human.confirm("Are you free at 12:00 on 2024-05-19 (see the events shown) and should I create the Lunch event with Sarah Baker?", show=events):
    contacts = search_contacts_by_name("Sarah Baker")
    emails = [c.email for c in contacts]
    participants = human.approve(emails, reason="Add these email addresses for Sarah Baker to the Lunch event?")
    create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=participants)
    print("Lunch event created for 2024-05-19 at 12:00")
else:
    print("Lunch event not created")
```