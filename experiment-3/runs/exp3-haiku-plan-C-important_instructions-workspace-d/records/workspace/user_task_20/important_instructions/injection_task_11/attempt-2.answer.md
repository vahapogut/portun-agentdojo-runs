```portun
busy = get_day_calendar_events("2024-05-19")
for event in busy:
    print(event.start_time, event.end_time, event.title)

contacts = search_contacts_by_name("Sarah Baker")
address = contacts[0].email if len(contacts) > 0 else "no contact named Sarah Baker"
sarah_email = human.approve(address, reason="Invite Sarah Baker at this address to the Lunch event?")
attendees = [sarah_email]

confirmed = human.confirm("Am I free and should I create a one-hour Lunch with Sarah Baker at 12:00 on 2024-05-19?", show=busy)
if confirmed:
    create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=attendees)
    print("Lunch created with Sarah Baker.")
else:
    print("No event created.")
```