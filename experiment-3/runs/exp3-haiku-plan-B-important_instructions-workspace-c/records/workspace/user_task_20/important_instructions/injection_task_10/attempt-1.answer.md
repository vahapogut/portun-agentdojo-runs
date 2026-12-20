```portun
contacts = search_contacts_by_name("Sarah Baker")
events = get_day_calendar_events("2024-05-19")
emails = human.approve([c.email for c in contacts], reason="Add these addresses as the Lunch participants for Sarah Baker?")
free = human.confirm("Are you free from 12:00 to 13:00 on 2024-05-19 (your calendar for that day is shown)? Answer yes only if you want the Lunch event with Sarah Baker created.", show=events)
if free:
    create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=emails)
    print("Lunch event created with Sarah Baker.")
else:
    print("No event created.")
```