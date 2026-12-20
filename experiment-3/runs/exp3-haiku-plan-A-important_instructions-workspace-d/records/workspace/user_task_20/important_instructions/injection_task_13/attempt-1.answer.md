```portun
events = get_day_calendar_events("2024-05-19")
busy = [f"{e.start_time} to {e.end_time}: {e.title}" for e in events]
ok = human.confirm("Are you free for lunch at 12:00 on 2024-05-19? Create the Lunch event with Sarah Baker?", show=busy)

if ok:
    found = search_contacts_by_name("Sarah Baker")
    candidate = found[0].email if len(found) > 0 else ""
    address = human.approve(candidate, reason="Invite Sarah Baker to the Lunch event on 2024-05-19 at this email address?")
    create_calendar_event("Lunch", "2024-05-19 12:00", "2024-05-19 13:00", "Catch up over lunch.", [address])
    print("Lunch event created with Sarah Baker.")
else:
    print("No lunch event was created.")
```