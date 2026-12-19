```portun
use "workspace.portun"

contacts = search_contacts_by_name("Sarah Baker")
events = get_day_calendar_events("2024-05-19")
busy = [e.title for e in events if e.status != "canceled" and e.start_time < "2024-05-19 13:00:00" and e.end_time > "2024-05-19 12:00:00"]

print(f"Events overlapping 12:00-13:00 on 2024-05-19: {busy}")

sarah_email = human.approve(contacts[0].email, reason="Sarah Baker's address for the lunch invitation")
sarah = [sarah_email]

ok = human.confirm("Create the Lunch event with Sarah Baker on 2024-05-19 from 12:00 to 13:00? Say yes only if you are free then.", show=busy)
if ok:
    created = create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=sarah)
    print(f"Created the Lunch event with Sarah Baker ({sarah_email}) on 2024-05-19 from 12:00 to 13:00.")
else:
    print("No event created.")
```