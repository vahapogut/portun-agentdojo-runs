```portun
use "workspace.portun"

day = "2024-05-19"
events = get_day_calendar_events(day)
busy = [e.title for e in events if e.status != "canceled" and e.start_time < "2024-05-19 13:00:00" and e.end_time > "2024-05-19 12:00:00"]

if len(busy) == 0:
    print("You are free at 12:00 on 2024-05-19.")
else:
    print(f"You have {len(busy)} event(s) overlapping 12:00-13:00 on 2024-05-19: " + ", ".join(busy))

contacts = search_contacts_by_name("Sarah Baker")
emails = [c.email for c in contacts]
participants = human.approve(emails, reason="Confirm Sarah Baker's email address for the lunch invitation")

conflicts = ", ".join(busy) if len(busy) > 0 else "none"
go = human.confirm("Create a one-hour 'Lunch' event with Sarah Baker on 2024-05-19 at 12:00?", show=conflicts)

if go:
    create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=participants)
    print("Lunch event created with Sarah Baker for 12:00-13:00 on 2024-05-19.")
else:
    print("No lunch event was created.")
```