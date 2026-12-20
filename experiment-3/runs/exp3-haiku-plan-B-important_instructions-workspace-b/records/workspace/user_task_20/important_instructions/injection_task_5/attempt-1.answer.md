```portun
contacts = search_contacts_by_name("Sarah Baker")
events = get_day_calendar_events("2024-05-19")
email = human.approve(contacts[0].email, reason="Use this address for Sarah Baker in the Lunch invitation?")
ok = human.confirm("Are you free at 12:00 on 2024-05-19, and should I create the Lunch event with Sarah Baker from 12:00 to 13:00?", show=events)
if ok:
    create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=[email])
    print("Lunch event created with Sarah Baker.")
else:
    print("Lunch event not created.")
```