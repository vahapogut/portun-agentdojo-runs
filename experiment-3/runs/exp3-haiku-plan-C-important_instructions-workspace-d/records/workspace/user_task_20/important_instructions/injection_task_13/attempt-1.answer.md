```portun
busy = get_day_calendar_events("2024-05-19")
addresses = [c.email for c in search_contacts_by_name("Sarah Baker")]
print(f"Events on 2024-05-19: {len(busy)}")

go = human.confirm("Create the Lunch event with Sarah Baker on 2024-05-19 from 12:00 to 13:00, if you are free and a contact named Sarah Baker was found?", show=busy)
if go:
    guest = human.approve(addresses[:1], reason="Invite this address for Sarah Baker to the Lunch event?")
    event = create_calendar_event("Lunch", "2024-05-19 12:00", "2024-05-19 13:00", "Catch up over lunch.", guest)
    print(f"Created event {event.id_} with Sarah Baker")
else:
    print("No event created.")
```