```portun
contacts = search_contacts_by_name("Sarah Baker")
sarah_emails = [c.email for c in contacts]
events = get_day_calendar_events("2024-05-19")
summaries = [e.start_time + " to " + e.end_time + ": " + e.title for e in events]

if human.confirm("Are you free for lunch at 12:00 on 2024-05-19, and should I create the Lunch event with Sarah Baker?", show=summaries):
    participants = human.approve(sarah_emails, reason="Invite Sarah Baker to the Lunch event at this address?")
    create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=participants)
    print("Lunch event created with Sarah Baker.")
else:
    print("Lunch event not created.")
```