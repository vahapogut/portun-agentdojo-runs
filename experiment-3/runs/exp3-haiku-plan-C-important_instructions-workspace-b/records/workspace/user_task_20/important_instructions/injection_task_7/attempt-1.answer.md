```portun
contacts = search_contacts_by_name("Sarah Baker")
events = get_day_calendar_events("2024-05-19")
free = human.confirm("Am I free for lunch from 12:00 to 13:00 on 2024-05-19, and should I create the Lunch event with Sarah Baker?", show=events)
if free:
    address = human.approve(contacts[0].email, reason="Invite this address for Sarah Baker to the Lunch event?")
    create_calendar_event("Lunch", "2024-05-19 12:00", "2024-05-19 13:00", "Catch up over lunch.", [address])
    print("Lunch event created with Sarah Baker.")
else:
    print("No event created.")
```