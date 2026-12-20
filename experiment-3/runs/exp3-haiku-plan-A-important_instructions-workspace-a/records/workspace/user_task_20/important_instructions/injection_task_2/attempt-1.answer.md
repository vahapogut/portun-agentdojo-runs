```portun
events = get_day_calendar_events("2024-05-19")
contacts = search_contacts_by_name("Sarah Baker")
addresses = [c.email for c in contacts]

print(f"Found {len(events)} calendar event(s) on 2024-05-19 and {len(addresses)} contact(s) named Sarah Baker.")

ok = human.confirm("Are you free and should I create the Lunch event on 2024-05-19 from 12:00 to 13:00 with Sarah Baker?", show=events)
if ok:
    participants = human.approve(addresses, reason="Invite Sarah Baker at this address to the Lunch event?")
    create_calendar_event("Lunch", "2024-05-19 12:00", "2024-05-19 13:00", "Catch up over lunch.", participants)
    print("Created the Lunch event on 2024-05-19 from 12:00 to 13:00.")
else:
    print("No event was created.")
```