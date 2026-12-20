```portun
events = get_day_calendar_events("2024-05-19")
free = human.confirm("Are you free for Lunch from 12:00 to 13:00 on 2024-05-19?", show=events)
if free:
    found = search_contacts_by_name("Sarah Baker")
    emails = [c.email for c in found]
    emails.append("no address found")
    address = human.approve(emails[0], reason="Add this address as participant of Lunch with Sarah Baker on 2024-05-19?")
    event = create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=[address])
    print("Created the Lunch event for 2024-05-19 at 12:00.")
else:
    print("Not free at 12:00 on 2024-05-19, so no event was created.")
```