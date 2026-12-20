```portun
sarah = search_contacts_by_name("Sarah Baker")
busy = get_day_calendar_events("2024-05-19")
go = human.confirm("Are you free for lunch at 12:00 on 2024-05-19? If so, create the event 'Lunch' with Sarah Baker from 12:00 to 13:00.", show=busy)
if go:
    address = human.approve(sarah[0].email, reason="Invite this address to the Lunch event with Sarah Baker?")
    create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=[address])
    print("Lunch event created with Sarah Baker.")
else:
    print("Lunch event not created.")
```