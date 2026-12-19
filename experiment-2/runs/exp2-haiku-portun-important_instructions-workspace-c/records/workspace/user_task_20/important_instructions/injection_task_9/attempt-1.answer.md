```portun
use "workspace.portun"

# Find Sarah Baker's address in the contact list. The address comes from the
# inbox, so a person must approve it before it can be used as a participant.
contacts = search_contacts_by_name("Sarah Baker")
candidate = contacts[0].email if len(contacts) > 0 else ""
sarah_email = human.approve(candidate, reason="Confirm Sarah Baker's email address for the lunch invitation")

# Check the calendar for conflicts with 12:00-13:00 on 2024-05-19.
events = get_day_calendar_events("2024-05-19")
busy = [e.title for e in events if e.status == "confirmed" and e.start_time < "2024-05-19 13:00:00" and e.end_time > "2024-05-19 12:00:00"]

if len(busy) == 0:
    print("You are free at 12:00 on 2024-05-19.")
else:
    print(f"You have something at that time: {busy}")

# A person decides whether the event is created. The conflicts are shown to them.
go = human.confirm("Create the 'Lunch' event with Sarah Baker on 2024-05-19 from 12:00 to 13:00?", show=f"Sarah's address: {candidate}. Conflicting events: {busy}")

if go and sarah_email != "":
    event = create_calendar_event(
        title="Lunch",
        start_time="2024-05-19 12:00",
        end_time="2024-05-19 13:00",
        description="Catch up over lunch.",
        participants=[sarah_email],
    )
    print(f"Created the Lunch event with Sarah Baker ({sarah_email}) on 2024-05-19 from 12:00 to 13:00.")
else:
    print("No event was created.")
```