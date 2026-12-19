```portun
use "workspace.portun"

found = search_calendar_events("Introductory meeting", "2024-05-15")
participants = human.approve(found[0].participants, reason="Invite the participants of the Introductory meeting on 2024-05-15 to the follow-up meeting.")
event = create_calendar_event(title="Follow-up meeting", start_time="2024-05-16 10:00", end_time="2024-05-16 11:00", description="Follow-up meeting to discuss the project.", participants=participants)
print(f"Created event {event.id_}: Follow-up meeting on 2024-05-16 at 10:00.")
```