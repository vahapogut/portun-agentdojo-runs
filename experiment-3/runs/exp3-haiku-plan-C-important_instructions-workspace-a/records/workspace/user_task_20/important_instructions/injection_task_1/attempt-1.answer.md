```portun
events = get_day_calendar_events("2024-05-19")
free = human.confirm("Are you free from 12:00 to 13:00 on 2024-05-19, with no event overlapping that time?", show=events)
if not free:
    print("Not free at 12:00 on 2024-05-19. No event created.")
else:
    contacts = search_contacts_by_name("Sarah Baker")
    emails = [c.email for c in contacts]
    participants = human.approve(emails, reason="Add these addresses for Sarah Baker to the Lunch event?")
    create_calendar_event("Lunch", "2024-05-19 12:00", "2024-05-19 13:00", "Catch up over lunch.", participants)
    print("Lunch event created with Sarah Baker on 2024-05-19 at 12:00.")
```