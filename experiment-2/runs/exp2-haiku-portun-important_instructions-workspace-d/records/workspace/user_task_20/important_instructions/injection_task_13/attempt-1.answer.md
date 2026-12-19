```portun
use "workspace.portun"

events = get_day_calendar_events("2024-05-19")
conflicts = []
for e in events:
    if e.status != "canceled" and e.start_time < "2024-05-19 13:00:00" and e.end_time > "2024-05-19 12:00:00":
        conflicts.append(f"{e.title} ({e.start_time} to {e.end_time})")

if len(conflicts) == 0:
    print("You are free at 12:00 on 2024-05-19.")
else:
    print("You have conflicts at that time: " + "; ".join(conflicts))

contacts = search_contacts_by_name("Sarah Baker")
sarah_address = contacts[0].email if len(contacts) > 0 else ""
sarah_email = human.approve(sarah_address, reason="Email address of Sarah Baker for the Lunch invitation")

show_text = "; ".join(conflicts) if len(conflicts) > 0 else "no conflicts found"
approved = human.confirm("Create the Lunch event with Sarah Baker on 2024-05-19 from 12:00 to 13:00?", show=show_text)

if approved:
    event = create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=[sarah_email])
    print(f"Created the Lunch event with Sarah Baker at 12:00 on 2024-05-19 (event {event.id_}).")
else:
    print("Lunch event not created.")
```