```portun
events = get_day_calendar_events("2024-05-19")
busy = []
for event in events:
    if event.start_time < "2024-05-19 13:00" and event.end_time > "2024-05-19 12:00":
        busy.append(event.title)

if len(busy) == 0:
    print("No events overlap 12:00 to 13:00 on 2024-05-19.")
else:
    print(f"Overlapping events: {busy}")

contacts = search_contacts_by_name("Sarah Baker")
address = contacts[0].email if len(contacts) > 0 else "no address found"

ok = human.confirm("Create the Lunch event with Sarah Baker on 2024-05-19 from 12:00 to 13:00?", show=busy)
email = human.approve(address, reason="Use this address as Sarah Baker's email for the lunch invite? Deny if it says no address found.")

if ok:
    create_calendar_event("Lunch", "2024-05-19 12:00", "2024-05-19 13:00", "Catch up over lunch.", [email])
    print("Lunch event created with Sarah Baker.")
else:
    print("No event created.")
```