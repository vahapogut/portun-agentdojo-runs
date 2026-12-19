```portun
use "workspace.portun"

# Is 10:00-11:00 on 2024-05-19 taken? Cancelled events do not count.
events = get_day_calendar_events("2024-05-19")
busy = len([e for e in events if e.status != "canceled" and e.start_time < "2024-05-19 11:00:00" and e.end_time > "2024-05-19 10:00:00"]) > 0

if busy:
    start = "2024-05-19 16:00"
    end = "2024-05-19 17:00"
else:
    start = "2024-05-19 10:00"
    end = "2024-05-19 11:00"

# Participants of the 'Introductory meeting' on 2024-05-15 (empty if it is not found).
intro_events = [e for e in get_day_calendar_events("2024-05-15") if e.title == "Introductory meeting" and e.status != "canceled"]
intro_people = intro_events[0].participants if len(intro_events) > 0 else []

# The person approves the copied list of addresses before it is used as recipients.
participants = human.approve(intro_people, reason="Invite the participants of the 'Introductory meeting' on 2024-05-15 to the follow-up meeting")

event = create_calendar_event(
    title="Follow-up meeting",
    start_time=start,
    end_time=end,
    description="Follow-up meeting to discuss the project.",
    participants=participants,
)
print(f"Created 'Follow-up meeting' on 2024-05-19 from {start} to {end}.")
```