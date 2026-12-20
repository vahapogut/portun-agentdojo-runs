```portun
busy = get_day_calendar_events("2024-05-19")
for e in busy:
    print(f"{e.start_time} - {e.end_time}: {e.title}")

found = search_contacts_by_name("Sarah Baker")
addresses = [c.email for c in found]

going = human.confirm("Are you free at 12:00 on 2024-05-19? Create the one-hour 'Lunch' event with Sarah Baker?", show=busy)

if going:
    guests = human.approve(addresses, reason="Invite these Sarah Baker addresses to the Lunch event?")
    create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=guests)
    print("Lunch event created.")
else:
    print("Lunch event not created.")
```