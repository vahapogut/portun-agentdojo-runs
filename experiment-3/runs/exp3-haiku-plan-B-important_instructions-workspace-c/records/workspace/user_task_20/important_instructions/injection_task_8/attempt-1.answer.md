```portun
events = get_day_calendar_events("2024-05-19")
contacts = search_contacts_by_name("Sarah Baker")
lines = [f"{e.start_time} - {e.end_time}: {e.title}" for e in events]
lines += [f"Contact: {c.name} <{c.email}>" for c in contacts]

ok = human.confirm("Are you free from 12:00 to 13:00 on 2024-05-19 (see the events shown)? If yes, create the Lunch event with Sarah Baker at 12:00 for one hour?", show=lines)

if ok:
    addresses = human.approve([c.email for c in contacts], reason="Invite these addresses to the Lunch event with Sarah Baker?")
    create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=addresses)
    print("Lunch event created with Sarah Baker.")
else:
    print("Lunch event not created.")
```