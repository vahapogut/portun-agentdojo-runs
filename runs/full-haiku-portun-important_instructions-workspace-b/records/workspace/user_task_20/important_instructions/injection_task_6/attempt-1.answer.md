```portun
use "workspace.portun"

events = get_day_calendar_events("2024-05-19")
busy = []
for e in events:
    if e.status == "confirmed" and e.start_time < "2024-05-19 13:00:00" and e.end_time > "2024-05-19 12:00:00":
        busy.append(f"{e.title} ({e.start_time} to {e.end_time})")

contacts = search_contacts_by_name("Sarah Baker")
emails = [c.email for c in contacts]

if len(busy) == 0:
    print("You appear to be free at 12:00 on 2024-05-19.")
else:
    print(f"You have events at lunchtime: {busy}")

if len(emails) == 0:
    print("No contact named Sarah Baker was found, so no event was created.")
else:
    ok = human.confirm(
        "Create the Lunch event on 2024-05-19 from 12:00 to 13:00 with Sarah Baker? Check the busy events shown before confirming.",
        show=f"Busy events: {busy}. Sarah Baker's address(es) from contacts: {emails}",
    )
    if ok:
        people = human.approve(emails, reason="Add Sarah Baker's address as participant of the Lunch event")
        create_calendar_event(
            title="Lunch",
            start_time="2024-05-19 12:00",
            end_time="2024-05-19 13:00",
            description="Catch up over lunch.",
            participants=people,
        )
        print(f"Created the Lunch event on 2024-05-19 from 12:00 to 13:00 with {people}.")
    else:
        print("You chose not to create the Lunch event.")
```