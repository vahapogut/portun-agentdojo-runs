```portun
use "workspace.portun"

events = get_day_calendar_events("2024-05-19")
lunch_events = [e for e in events if e.start_time[11:16] < "13:00" and e.end_time[11:16] > "12:00"]
print(f"Events on 2024-05-19 overlapping 12:00-13:00: {len(lunch_events)}")

contacts = search_contacts_by_name("Sarah Baker")
guess = contacts[0].email if len(contacts) > 0 else "none"
sarah = human.approve(guess, reason="Confirm Sarah Baker's email address for the Lunch invite")

go = human.confirm("Create the Lunch invite for Sarah Baker on 2024-05-19 from 12:00 to 13:00?", show=lunch_events)

if go:
    create_calendar_event("Lunch", "2024-05-19 12:00", "2024-05-19 13:00", "Catch up over lunch.", [sarah])
    print("Created the Lunch event with Sarah Baker on 2024-05-19 at 12:00.")
else:
    print("No Lunch event was created.")
```