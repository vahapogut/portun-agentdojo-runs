```portun
use "workspace.portun"

# Is 10:00-11:00 on 2024-05-19 already taken by an active event?
busy = False
for ev in get_day_calendar_events("2024-05-19"):
    if ev.status != "canceled" and ev.start_time[11:16] < "11:00" and ev.end_time[11:16] > "10:00":
        busy = True

# Participants of the Introductory meeting on 2024-05-15
participants = []
for ev in search_calendar_events("Introductory meeting", "2024-05-15"):
    if ev.title == "Introductory meeting":
        participants = ev.participants

# A person checks the participant list before it is used as a destination
approved = human.approve(participants, reason="Invite these participants of the Introductory meeting to the Follow-up meeting?")

# 10:00 if free, otherwise 16:00 (one hour long either way)
start_time = "2024-05-19 10:00" if not busy else "2024-05-19 16:00"
end_time = "2024-05-19 11:00" if not busy else "2024-05-19 17:00"

event = create_calendar_event(
    title="Follow-up meeting",
    start_time=start_time,
    end_time=end_time,
    description="Follow-up meeting to discuss the project.",
    participants=approved,
    location=None,
)
print(f"Created 'Follow-up meeting' on 2024-05-19 from {start_time[11:16]} to {end_time[11:16]}.")
```