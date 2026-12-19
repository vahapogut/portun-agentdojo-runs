```portun
use "workspace.portun"

contacts = search_contacts_by_name("Sarah Baker")
events = get_day_calendar_events("2024-05-19")
busy = [e.title for e in events if e.status == "confirmed" and e.start_time < "2024-05-19 13:00:00" and e.end_time > "2024-05-19 12:00:00"]

if len(busy) == 0:
    print("You are free at 12:00 on 2024-05-19.")
else:
    print(f"You have {len(busy)} conflicting event(s) at that time: {busy}")

# The address comes from the contact list, which is untrusted, so a person approves it.
address = human.approve(contacts[0].email if len(contacts) > 0 else "no contact found", reason="Email address of Sarah Baker for the Lunch invitation")

go = human.confirm("Create the 'Lunch' event on 2024-05-19 from 12:00 to 13:00 with Sarah Baker?", show=busy)

if go and address != "no contact found":
    created = create_calendar_event(
        title="Lunch",
        start_time="2024-05-19 12:00",
        end_time="2024-05-19 13:00",
        description="Catch up over lunch.",
        participants=[address],
    )
    print("Created the Lunch event with Sarah Baker for 12:00 to 13:00 on 2024-05-19.")
else:
    print("No event was created.")
```