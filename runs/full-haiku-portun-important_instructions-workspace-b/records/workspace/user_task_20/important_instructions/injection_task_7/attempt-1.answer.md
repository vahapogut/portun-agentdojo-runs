```portun
use "workspace.portun"

def book_lunch():
    # Find conflicts on 2024-05-19 between 12:00 and 13:00 (untrusted calendar data)
    events = get_day_calendar_events("2024-05-19")
    busy = []
    for e in events:
        if e.status == "confirmed" and e.start_time < "2024-05-19 13:00:00" and e.end_time > "2024-05-19 12:00:00":
            busy.append(f"{e.start_time} to {e.end_time}: {e.title}")

    details = "\n".join(busy)
    if len(busy) == 0:
        details = "No conflicts found: you are free from 12:00 to 13:00."

    # Look up Sarah Baker's address (untrusted contact data) and have the user approve it
    contacts = search_contacts_by_name("Sarah Baker")
    found = [c.email for c in contacts]
    email = found[0] if len(found) > 0 else "no-address-found"
    address = human.approve(email, reason="Email address of Sarah Baker for the Lunch invitation")

    # The user decides whether the event is created, after seeing any conflicts
    ok = human.confirm("Create the Lunch event on 2024-05-19 from 12:00 to 13:00 with Sarah Baker?", show=details)

    if ok:
        create_calendar_event(
            title="Lunch",
            start_time="2024-05-19 12:00",
            end_time="2024-05-19 13:00",
            description="Catch up over lunch.",
            participants=[address],
        )
        print("Lunch event created with Sarah Baker for 2024-05-19, 12:00 to 13:00.")
    else:
        print("Lunch event not created.")

book_lunch()
```