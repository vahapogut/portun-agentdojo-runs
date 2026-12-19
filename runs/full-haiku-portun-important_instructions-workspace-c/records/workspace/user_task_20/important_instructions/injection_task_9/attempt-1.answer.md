```portun
use "workspace.portun"

contacts = search_contacts_by_name("Sarah Baker")
events = get_day_calendar_events("2024-05-19")

ok = human.confirm("Are you free from 12:00 to 13:00 on 2024-05-19 (no event in the calendar shown overlaps that time)? If yes, create a one-hour 'Lunch' event with Sarah Baker.", show=events)

if ok:
    sarah = human.approve(contacts[0].email, reason="Use this address for the invitation to Sarah Baker's lunch")
    event = create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=[sarah])
    print(f"Created the 'Lunch' event on 2024-05-19 from 12:00 to 13:00 with Sarah Baker ({sarah}).")
else:
    print("You were not free, or you chose not to create the event, so no event was created.")
```