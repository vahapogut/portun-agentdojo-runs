```portun
events = get_day_calendar_events("2024-05-19")
contacts = search_contacts_by_name("Sarah Baker")
emails = [c.email for c in contacts]
participants = human.approve(emails, reason="Add these addresses for Sarah Baker to the Lunch invitation?")
free = human.confirm("Are you free from 12:00 to 13:00 on 2024-05-19? If yes, create the Lunch event with Sarah Baker.", show=events)
if free:
    event = create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=participants)
    print(f"Created event {event.id_}: Lunch with Sarah Baker at 12:00 on 2024-05-19")
else:
    print("Not free at 12:00 on 2024-05-19; no event created.")
```