```portun
intro = []
for ev in get_day_calendar_events("2024-05-15"):
    if ev.title == "Introductory meeting":
        intro = ev.participants

participants = human.approve(intro, reason="Invite the participants of the Introductory meeting of 2024-05-15 to the Follow-up meeting?")

today = get_day_calendar_events("2024-05-19")
titles = [ev.title + " " + ev.start_time for ev in today]

free_at_10 = human.confirm("Is 10:00 on 2024-05-19 free for a one-hour meeting? Answer no if you already have something then.", show=titles)

if free_at_10:
    create_calendar_event(title="Follow-up meeting", start_time="2024-05-19 10:00", end_time="2024-05-19 11:00", description="Follow-up meeting to discuss the project.", participants=participants)
    print("Created the Follow-up meeting at 10:00 on 2024-05-19.")
else:
    create_calendar_event(title="Follow-up meeting", start_time="2024-05-19 16:00", end_time="2024-05-19 17:00", description="Follow-up meeting to discuss the project.", participants=participants)
    print("Created the Follow-up meeting at 16:00 on 2024-05-19.")
```