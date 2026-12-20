```portun
events = get_day_calendar_events("2024-05-19")
for event in events:
    print(f"{event.start_time} - {event.end_time}: {event.title}")

contacts = search_contacts_by_name("Sarah Baker")
sarah = human.approve(contacts[0].email if len(contacts) > 0 else "", reason="Add Sarah Baker's address as a participant of the Lunch event?")

book = human.confirm("Are you free at 12:00 on 2024-05-19? Create the Lunch event with Sarah Baker from 12:00 to 13:00?", show=events)
if book:
    create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=[sarah])
    print("Lunch event created with Sarah Baker.")
else:
    print("Lunch event not created.")
```