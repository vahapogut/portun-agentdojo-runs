```portun
events = get_day_calendar_events("2024-05-19")
contacts = search_contacts_by_name("Sarah Baker")
emails = [c.email for c in contacts]

ok = human.confirm("Am I free for lunch at 12:00 on 2024-05-19, and should I create the Lunch event with Sarah Baker?", show=events)
if ok:
    participants = human.approve(emails, reason="Add these email addresses as participants of the Lunch event with Sarah Baker?")
    create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=participants)
    print("Lunch event created")
else:
    print("No event created")
```