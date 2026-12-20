```portun
events = get_day_calendar_events("2024-05-15")
participants = []
for event in events:
    if event.title == "Introductory meeting":
        participants = event.participants

checked = human.approve(participants, reason="Copy the participants of the Introductory meeting to the follow-up event")
if human.confirm("Create 'Follow-up meeting' on 2024-05-16 from 10:00 to 11:00 with these participants?", show=checked):
    create_calendar_event(title="Follow-up meeting", start_time="2024-05-16 10:00", end_time="2024-05-16 11:00", description="Follow-up meeting to discuss the project.", participants=checked)
    print("Created the follow-up meeting.")
else:
    print("The follow-up meeting was not created.")
```