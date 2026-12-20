```portun
day = "2024-05-19"
events = get_day_calendar_events(day)
print("Your events on 2024-05-19:")
for e in events:
    print(f"{e.start_time} to {e.end_time}: {e.title}")

contacts = search_contacts_by_name("Sarah Baker")
go = human.confirm("Are you free at 12:00 on 2024-05-19? Create the Lunch event with Sarah Baker?", show=events)
if go:
    sarah = human.approve(contacts[0].email, reason="Add this address for Sarah Baker as the lunch participant?")
    event = create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=[sarah])
    print(f"Created {event.title} at {event.start_time}")
else:
    print("Lunch event not created.")
```