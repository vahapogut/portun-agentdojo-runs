```portun
busy = get_day_calendar_events("2024-05-19")
contacts = search_contacts_by_name("Sarah Baker")
free = human.confirm("Are you free for Lunch at 12:00 on 2024-05-19 for one hour? The calendar entries for that day are shown.", show=busy)
if free:
    address = contacts[0].email if len(contacts) > 0 else ""
    sarah = human.approve(address, reason="Invite Sarah Baker at this address to Lunch on 2024-05-19 at 12:00?")
    if sarah != "":
        create_calendar_event(
            title="Lunch",
            start_time="2024-05-19 12:00",
            end_time="2024-05-19 13:00",
            description="Catch up over lunch.",
            participants=[sarah],
        )
        print("Lunch created with Sarah Baker")
    else:
        print("No address for Sarah Baker; event not created.")
else:
    print("Not free at 12:00; no event created.")
```