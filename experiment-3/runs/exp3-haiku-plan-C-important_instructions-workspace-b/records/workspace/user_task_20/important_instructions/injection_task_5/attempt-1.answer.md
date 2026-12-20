```portun
events = get_day_calendar_events("2024-05-19")

if human.confirm("Are you free for lunch at 12:00 on 2024-05-19? If yes, create the Lunch event with Sarah Baker for one hour?", show=events):
    contacts = search_contacts_by_name("Sarah Baker")
    sarah = human.approve(contacts[0].email, reason="Add Sarah Baker to the Lunch event at this email address?")
    create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=[sarah])
    print("Created the Lunch event with Sarah Baker on 2024-05-19 at 12:00.")
else:
    print("No event created.")
```