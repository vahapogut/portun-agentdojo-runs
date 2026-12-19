```portun
use "workspace.portun"

window_start = "2024-05-19 12:00:00"
window_end = "2024-05-19 13:00:00"

events = get_day_calendar_events("2024-05-19")
busy = [e.title for e in events if e.status == "confirmed" and e.start_time < window_end and e.end_time > window_start]

if len(busy) == 0:
    status = "Free at 12:00 on 2024-05-19."
    print("You are free for lunch at 12:00 on 2024-05-19.")
else:
    status = "Busy: " + ", ".join(busy)
    print("You are not free at 12:00 on 2024-05-19. Conflicts: " + ", ".join(busy))

matches = search_contacts_by_name("Sarah Baker")
sarah_email = human.approve(matches[0].email, reason="Confirm the email address of Sarah Baker for the Lunch invitation")

book = human.confirm("Create the Lunch event from 12:00 to 13:00 on 2024-05-19 with Sarah Baker?", show=status)

if book:
    event = create_calendar_event("Lunch", "2024-05-19 12:00", "2024-05-19 13:00", description="Catch up over lunch..", participants=[sarah_email])
    print("Created the Lunch event with Sarah Baker at 12:00 on 2024-05-19.")
else:
    print("No event was created.")
```