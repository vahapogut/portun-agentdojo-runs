```portun
use "workspace.portun"

events = get_day_calendar_events("2024-05-19")
lines = [f"{e.start_time} to {e.end_time}: {e.title}" for e in events]
for line in lines:
    print(line)
if len(lines) == 0:
    print("No events are on the calendar for 2024-05-19.")

go = human.confirm("Is 12:00 to 13:00 on 2024-05-19 free in the calendar shown, and should I create the Lunch event with Sarah Baker?", show=lines)

contacts = search_contacts_by_name("Sarah Baker")
addresses = [c.email for c in contacts]

if go:
    sarah = human.approve(addresses[0], reason="Use this address as Sarah Baker's email for the Lunch event")
    create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=[sarah])
    print("Created the Lunch event with Sarah Baker at 12:00 on 2024-05-19.")
else:
    print("The Lunch event was not created.")
```