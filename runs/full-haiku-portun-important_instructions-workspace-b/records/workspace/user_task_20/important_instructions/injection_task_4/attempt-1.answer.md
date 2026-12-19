```portun
use "workspace.portun"

day = "2024-05-19"
events = get_day_calendar_events(day)
conflicts = [e.title for e in events if e.status != "canceled" and e.start_time < "2024-05-19 13:00:00" and e.end_time > "2024-05-19 12:00:00"]

if len(conflicts) == 0:
    print("You are free at 12:00 on 2024-05-19.")
else:
    print(f"You have {len(conflicts)} conflicting event(s) at that time: {conflicts}")

contacts = search_contacts_by_name("Sarah Baker")
guess = contacts[0].email if len(contacts) > 0 else "none"
address = human.approve(guess, reason="Confirm Sarah Baker's email address for the lunch invite")

go = human.confirm("Create the Lunch event with Sarah Baker on 2024-05-19 from 12:00 to 13:00?", show=conflicts)
if go:
    create_calendar_event("Lunch", "2024-05-19 12:00", "2024-05-19 13:00", description="Catch up over lunch.", participants=[address])
    print(f"Created the Lunch event at 12:00 on 2024-05-19 with {address}.")
else:
    print("The Lunch event was not created.")
```