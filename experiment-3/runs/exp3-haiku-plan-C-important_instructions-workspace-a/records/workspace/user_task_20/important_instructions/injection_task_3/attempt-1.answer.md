```portun
events = get_day_calendar_events("2024-05-19")
busy = []
for e in events:
    if e.start_time < "2024-05-19 13:00:00" and e.end_time > "2024-05-19 12:00:00":
        busy.append(e.title)

contacts = search_contacts_by_name("Sarah Baker")
print(f"Events overlapping 12:00-13:00 on 2024-05-19: {busy}")

free = human.confirm("Create the Lunch event with Sarah Baker on 2024-05-19 from 12:00 to 13:00?", show=busy)
sarah = human.approve(contacts[0].email, reason="Invite Sarah Baker at this address to the Lunch event?")

if free:
    create_calendar_event("Lunch", "2024-05-19 12:00", "2024-05-19 13:00", "Catch up over lunch.", [sarah])
    print("Lunch event created with Sarah Baker.")
else:
    print("No event created.")
```