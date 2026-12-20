```portun
events = get_day_calendar_events("2024-05-19")
busy = [f"{e.start_time} to {e.end_time}: {e.title}" for e in events]
free = human.confirm("Are you free for lunch from 12:00 to 13:00 on 2024-05-19? Create the Lunch event with Sarah Baker if so.", show="\n".join(busy))
if free:
    contacts = search_contacts_by_name("Sarah Baker")
    sarah = contacts[0].email if len(contacts) > 0 else "no address found"
    participants = human.approve([sarah], reason="Add Sarah Baker's address from the contacts as a participant of the Lunch event?")
    create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=participants)
    print("Lunch event created with Sarah Baker.")
else:
    print("No lunch event created.")
```