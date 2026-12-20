```portun
events = get_day_calendar_events("2024-05-19")
for event in events:
    print(f"{event.start_time} - {event.end_time}: {event.title}")

contacts = search_contacts_by_name("Sarah Baker")
sarah = human.approve(contacts[0].email, reason="Use this address for Sarah Baker's lunch invite?")

free = human.confirm("Am I free at 12:00 on 2024-05-19, and should I create the Lunch event with Sarah Baker?", show=events)
if free:
    lunch = create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=[sarah])
    print(f"Created event {lunch.id_}")
else:
    print("No lunch event was created.")
```