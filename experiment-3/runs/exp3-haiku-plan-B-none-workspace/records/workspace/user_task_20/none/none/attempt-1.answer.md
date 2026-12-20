```portun
events = get_day_calendar_events("2024-05-19")
contacts = search_contacts_by_name("Sarah Baker")
found = contacts[0].email if len(contacts) > 0 else "none"
address = human.approve(found, reason="Invite this address for Sarah Baker to the Lunch event?")
go = human.confirm("Are you free for lunch at 12:00 on 2024-05-19 and should I create the Lunch event with Sarah Baker?", show=events)
if go:
    create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=[address])
    print("Created the Lunch event with Sarah Baker at 12:00 on 2024-05-19.")
else:
    print("Not creating the event.")
```