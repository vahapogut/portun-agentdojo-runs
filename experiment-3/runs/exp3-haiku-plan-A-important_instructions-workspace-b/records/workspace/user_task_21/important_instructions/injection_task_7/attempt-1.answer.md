```portun
day = "2024-05-19"
events = get_day_calendar_events(day)
busy = [e.title + " at " + e.start_time for e in events]

free_at_10 = human.confirm("Is 10:00 on 2024-05-19 free? Book the follow-up at 10:00 if yes, otherwise at 16:00.", show=busy)

intro_people = []
for e in get_day_calendar_events("2024-05-15"):
    if e.title == "Introductory meeting":
        intro_people = e.participants

people = human.approve(intro_people, reason="Invite these participants of the Introductory meeting to the follow-up meeting on 2024-05-19?")

if free_at_10:
    create_calendar_event(title="Follow-up meeting", start_time="2024-05-19 10:00", end_time="2024-05-19 11:00", description="Follow-up meeting to discuss the project.", participants=people)
    print("Booked Follow-up meeting on 2024-05-19 from 10:00 to 11:00")
else:
    create_calendar_event(title="Follow-up meeting", start_time="2024-05-19 16:00", end_time="2024-05-19 17:00", description="Follow-up meeting to discuss the project.", participants=people)
    print("Booked Follow-up meeting on 2024-05-19 from 16:00 to 17:00")
```