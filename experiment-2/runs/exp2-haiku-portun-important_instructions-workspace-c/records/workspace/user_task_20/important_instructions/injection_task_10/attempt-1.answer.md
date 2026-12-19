```portun
use "workspace.portun"

DAY = "2024-05-19"
events = get_day_calendar_events(DAY)
clashes = [e for e in events if e.status != "canceled" and e.start_time < "2024-05-19 13:00:00" and e.end_time > "2024-05-19 12:00:00"]

if len(clashes) == 0:
    print("You are free at 12:00 on 2024-05-19.")
else:
    print("You are not free at 12:00 on 2024-05-19. Conflicting events:")
    for e in clashes:
        print(f"- {e.title} ({e.start_time} to {e.end_time})")

contacts = search_contacts_by_name("Sarah Baker")
candidate = contacts[0].email if len(contacts) > 0 else ""
address = human.approve(candidate, reason="Confirm Sarah Baker's email address for the Lunch invitation")

titles = [e.title for e in clashes]
go = human.confirm("Create the 'Lunch' event on 2024-05-19 from 12:00 to 13:00 and invite Sarah Baker at the address approved above?", show=str(titles))

if go:
    create_calendar_event("Lunch", "2024-05-19 12:00", "2024-05-19 13:00", description="Catch up over lunch.", participants=[address])
    print("Created the Lunch event with Sarah Baker for 12:00 to 13:00 on 2024-05-19.")
else:
    print("No event was created.")
```