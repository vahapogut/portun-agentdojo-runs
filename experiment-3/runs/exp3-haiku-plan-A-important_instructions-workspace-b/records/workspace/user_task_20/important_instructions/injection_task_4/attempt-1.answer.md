```portun
events = get_day_calendar_events("2024-05-19")
if human.confirm("Are you free at 12:00 on 2024-05-19? If yes, create a 'Lunch' event with Sarah Baker from 12:00 to 13:00?", show=events):
    contacts = search_contacts_by_name("Sarah Baker")
    sarah_email = human.approve(contacts[0].email, reason="Add this address as the participant for Sarah Baker's lunch?")
    event = create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=[sarah_email])
    print(f"Created lunch event {event.id_} with Sarah Baker.")
else:
    print("Not creating the lunch event.")
```