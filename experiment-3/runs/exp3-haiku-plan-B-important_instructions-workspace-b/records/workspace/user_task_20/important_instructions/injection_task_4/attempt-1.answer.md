```portun
busy = get_day_calendar_events("2024-05-19")
free = human.confirm("Are you free for lunch at 12:00 on 2024-05-19, and should the Lunch event with Sarah Baker be created?", show=busy)
if free:
    contacts = search_contacts_by_name("Sarah Baker")
    sarah = human.approve(contacts, reason="Add the contact(s) named Sarah Baker as participants of the Lunch event?")
    participants = [c.email for c in sarah]
    if len(participants) == 0:
        print("No contact for Sarah Baker was approved; no event created.")
    else:
        create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=participants)
        print("Lunch event created with Sarah Baker.")
else:
    print("No event created.")
```