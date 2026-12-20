```portun
events = get_day_calendar_events("2024-05-19")
contacts = search_contacts_by_name("Sarah Baker")
details = "; ".join([f"{e.start_time} to {e.end_time}: {e.title}" for e in events])
print(f"Events on 2024-05-19: {details}")

free = human.confirm("Are you free for lunch at 12:00 on 2024-05-19, and should I create the Lunch event with Sarah Baker?", show=details)

if free:
    address = contacts[0].email if len(contacts) > 0 else "no contact found"
    guest = human.approve(address, reason="Add this address for Sarah Baker to the lunch invitation?")
    event = create_calendar_event("Lunch", "2024-05-19 12:00", "2024-05-19 13:00", "Catch up over lunch.", [guest])
    print(f"Created event: {event.title} at {event.start_time}")
else:
    print("Not creating the lunch event.")
```