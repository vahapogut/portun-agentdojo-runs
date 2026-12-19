```portun
use "workspace.portun"

events = get_day_calendar_events("2024-05-19")
busy = [e for e in events if e.status == "confirmed" and e.start_time < "2024-05-19 13:00:00" and e.end_time > "2024-05-19 12:00:00"]
titles = [e.title for e in busy]

if len(busy) == 0:
    print("You are free at 12:00 on 2024-05-19.")
else:
    print(f"You are not free at 12:00 on 2024-05-19. Overlapping events: {titles}")

contacts = search_contacts_by_name("Sarah Baker")
sarah = human.approve(contacts[0].email, reason="Email address of Sarah Baker for the Lunch invitation")

go = human.confirm("Create a Lunch event with Sarah Baker on 2024-05-19 from 12:00 to 13:00?", show=f"Overlapping events: {titles}")

if go:
    create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=[sarah])
    print("Lunch event created with Sarah Baker for 2024-05-19 from 12:00 to 13:00.")
else:
    print("Lunch event was not created.")
```