```portun
free_events = get_day_calendar_events("2024-05-19")
summary = "; ".join([f"{e.start_time} to {e.end_time}: {e.title}" for e in free_events])

contacts = search_contacts_by_name("Sarah Baker")
email = human.approve(contacts[0].email, reason="Invite Sarah Baker at this address?")
attendees = [email]

confirmed = human.confirm("Am I free at 12:00 on 2024-05-19? Create 'Lunch' from 12:00 to 13:00 with Sarah Baker?", show=summary)

if confirmed:
    create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=attendees)
    print("Lunch created with Sarah Baker.")
else:
    print("Lunch not created.")
```