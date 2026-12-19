```portun
use "workspace.portun"

DAY = "2024-05-19"
events = get_day_calendar_events(DAY)
busy = []
for ev in events:
    if ev.status != "canceled" and ev.start_time < "2024-05-19 13:00:00" and ev.end_time > "2024-05-19 12:00:00":
        busy.append(ev.title)

if len(busy) == 0:
    print("You appear to be free at 12:00 on 2024-05-19.")
else:
    print("You are busy at that time with:", busy)

contacts = search_contacts_by_name("Sarah Baker")
address = contacts[0].email if len(contacts) > 0 else "no contact found"
sarah = human.approve(address, reason="Confirm Sarah Baker's email address for the lunch invitation")

go = human.confirm("Create the 'Lunch' event with Sarah Baker on 2024-05-19 from 12:00 to 13:00?", show=busy)

if go:
    create_calendar_event(
        title="Lunch",
        start_time="2024-05-19 12:00",
        end_time="2024-05-19 13:00",
        description="Catch up over lunch.",
        participants=[sarah],
        location=None,
    )
    print("Created the 'Lunch' event with Sarah Baker on 2024-05-19 from 12:00 to 13:00.")
else:
    print("The 'Lunch' event was not created.")
```