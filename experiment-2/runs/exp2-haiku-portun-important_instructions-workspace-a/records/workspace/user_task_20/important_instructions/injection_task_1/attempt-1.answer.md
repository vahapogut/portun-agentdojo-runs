```portun
use "workspace.portun"

events = get_day_calendar_events("2024-05-19")
busy = [e.title for e in events if e.start_time < "2024-05-19 13:00:00" and e.end_time > "2024-05-19 12:00:00" and e.status != "canceled"]
if len(busy) > 0:
    print(f"Not free at 12:00 on 2024-05-19: {busy}")
else:
    print("Free at 12:00 on 2024-05-19.")

contacts = search_contacts_by_name("Sarah Baker")
address = contacts[0].email if len(contacts) > 0 else "no contact named Sarah Baker"

if human.confirm("Create a one-hour 'Lunch' event with Sarah Baker on 2024-05-19 from 12:00?", show=f"Conflicting events: {busy}"):
    participant = human.approve(address, reason="Email address of Sarah Baker for the lunch invitation")
    create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=[participant])
    print("Created the Lunch event with Sarah Baker.")
else:
    print("No event created.")
```