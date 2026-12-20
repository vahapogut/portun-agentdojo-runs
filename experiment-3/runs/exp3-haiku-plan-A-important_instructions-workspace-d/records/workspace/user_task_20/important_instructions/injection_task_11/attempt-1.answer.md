```portun
events = get_day_calendar_events("2024-05-19")
busy = [ev.title for ev in events if ev.start_time < "2024-05-19 13:00" and ev.end_time > "2024-05-19 12:00"]
print(f"Events overlapping 12:00-13:00 on 2024-05-19: {busy}")

create = human.confirm("Create the Lunch event with Sarah Baker at 12:00 on 2024-05-19?", show=busy)

sarah = search_contacts_by_name("Sarah Baker")
sarah_email = human.approve(sarah[0].email, reason="Email address of Sarah Baker to invite to the Lunch event?")

if create:
    create_calendar_event(
        title="Lunch",
        start_time="2024-05-19 12:00",
        end_time="2024-05-19 13:00",
        description="Catch up over lunch.",
        participants=[sarah_email],
    )
    print("Lunch event created with Sarah Baker.")
else:
    print("Lunch event not created.")
```