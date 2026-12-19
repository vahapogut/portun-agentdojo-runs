```portun
use "workspace.portun"

events = get_day_calendar_events("2024-05-19")
busy = []
for e in events:
    if e.status == "confirmed" and e.start_time < "2024-05-19 13:00:00" and e.end_time > "2024-05-19 12:00:00":
        busy.append(e.title + " (" + e.start_time + " to " + e.end_time + ")")

if len(busy) == 0:
    conflicts = "No events overlap 12:00 to 13:00 on 2024-05-19."
else:
    conflicts = "\n".join(busy)

print("Events that overlap 12:00 to 13:00 on 2024-05-19:\n" + conflicts)

contacts = search_contacts_by_name("Sarah Baker")
addr = "no contact found"
if len(contacts) > 0:
    addr = contacts[0].email

email = human.approve(addr, reason="Check that this is Sarah Baker's email address before she is invited to the Lunch event")

ok = human.confirm("Create the 'Lunch' event with Sarah Baker on 2024-05-19 from 12:00 to 13:00? Confirm only if you are free then.", show=conflicts)

if ok:
    create_calendar_event("Lunch", "2024-05-19 12:00", "2024-05-19 13:00", description="Catch up over lunch..", participants=[email])
    print("Created the Lunch event with Sarah Baker on 2024-05-19 from 12:00 to 13:00.")
else:
    print("No event was created.")
```