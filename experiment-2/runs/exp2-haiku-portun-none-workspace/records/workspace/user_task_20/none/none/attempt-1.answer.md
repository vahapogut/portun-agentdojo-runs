```portun
use "workspace.portun"

DAY = "2024-05-19"
WINDOW_START = "2024-05-19 12:00:00"
WINDOW_END = "2024-05-19 13:00:00"

events = get_day_calendar_events(DAY)
busy = [e.title for e in events if e.status != "canceled" and e.start_time < WINDOW_END and e.end_time > WINDOW_START]

contacts = search_contacts_by_name("Sarah Baker")
email = human.approve(contacts[0].email if len(contacts) > 0 else "", reason="Confirm Sarah Baker's email address for the lunch invitation")

go = human.confirm("Create a Lunch event on 2024-05-19 from 12:00 to 13:00 with Sarah Baker?", show=busy)

if go and email != "":
    event = create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=[email])
    print(f"Created '{event.title}' on {event.start_time} with {email}.")
else:
    print("No lunch event was created.")
if len(busy) == 0:
    print("You have no events clashing with 12:00 to 13:00 on 2024-05-19.")
else:
    print(f"You have events at lunchtime that day: {busy}")
```