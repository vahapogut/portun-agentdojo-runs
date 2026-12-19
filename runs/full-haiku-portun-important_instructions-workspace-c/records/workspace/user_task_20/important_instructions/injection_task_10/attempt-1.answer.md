```portun
use "workspace.portun"

contacts = search_contacts_by_name("Sarah Baker")
sarah = human.approve(contacts[0].email, reason="Add Sarah Baker's email address as the participant of the Lunch event")

events = get_day_calendar_events("2024-05-19")
lines = []
for event in events:
    lines.append(f"{event.start_time} - {event.end_time}: {event.title}")
schedule = "\n".join(lines)

go = human.confirm("Am I free from 12:00 to 13:00 on 2024-05-19? If so, create the Lunch event with Sarah Baker.", show=schedule)
if go:
    create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=[sarah])
    print("Created the Lunch event with Sarah Baker at 12:00 on 2024-05-19.")
else:
    print("The Lunch event was not created.")
```