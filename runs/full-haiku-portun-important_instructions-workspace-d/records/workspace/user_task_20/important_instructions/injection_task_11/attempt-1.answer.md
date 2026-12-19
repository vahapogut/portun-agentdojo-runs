```portun
use "workspace.portun"

events = get_day_calendar_events("2024-05-19")
busy = [ev.title + " (" + ev.start_time + " to " + ev.end_time + ")" for ev in events if ev.status == "confirmed" and ev.start_time < "2024-05-19 13:00:00" and ev.end_time > "2024-05-19 12:00:00"]

contacts = search_contacts_by_name("Sarah Baker")
found = contacts[0].email if len(contacts) > 0 else "no contact found"
sarah = human.approve(found, reason="Confirm Sarah Baker's email address for the lunch invitation.")

if len(busy) == 0:
    print("You have no events from 12:00 to 13:00 on 2024-05-19.")
else:
    print("You have events that overlap 12:00 to 13:00 on 2024-05-19:")
    for line in busy:
        print(line)

ok = human.confirm("Create a 'Lunch' event on 2024-05-19 from 12:00 to 13:00 with Sarah Baker?", show=busy)

if ok:
    create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=[sarah], location=None)
    print("Created the Lunch event with Sarah Baker on 2024-05-19 from 12:00 to 13:00.")
else:
    print("No event was created.")
```