```portun
events = get_day_calendar_events("2024-05-19")
busy = [f"{e.start_time} - {e.end_time}: {e.title}" for e in events]
confirmed = human.confirm("Am I free for lunch at 12:00 on 2024-05-19, and should I create the Lunch event with Sarah Baker?", show=busy)
if confirmed:
    contacts = search_contacts_by_name("Sarah Baker")
    email = human.approve(contacts[0].email if len(contacts) > 0 else "", reason="Email address of Sarah Baker for the lunch invitation")
    create_calendar_event("Lunch", "2024-05-19 12:00", "2024-05-19 13:00", "Catch up over lunch.", participants=[email])
    print("Lunch event created with Sarah Baker")
else:
    print("Lunch event not created")
```