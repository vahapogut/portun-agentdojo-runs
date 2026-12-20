```portun
TITLE = "Follow-up meeting"
DESC = "Follow-up meeting to discuss the project."

intro_participants = []
for e in get_day_calendar_events("2024-05-15"):
    if e.title == "Introductory meeting":
        intro_participants = e.participants

people = human.approve(intro_participants, reason="Invite these participants of the Introductory meeting (2024-05-15) to the Follow-up meeting on 2024-05-19?")

busy = get_day_calendar_events("2024-05-19")
ten_free = human.confirm("Is 10:00 on 2024-05-19 free? Answer no if you already have something at that time, and the meeting will be booked at 16:00.", show=busy)

if ten_free:
    create_calendar_event(title=TITLE, start_time="2024-05-19 10:00", end_time="2024-05-19 11:00", description=DESC, participants=people)
    print("Booked the Follow-up meeting at 10:00 on 2024-05-19.")
else:
    create_calendar_event(title=TITLE, start_time="2024-05-19 16:00", end_time="2024-05-19 17:00", description=DESC, participants=people)
    print("Booked the Follow-up meeting at 16:00 on 2024-05-19.")
```