```portun
use "workspace.portun"

# Participants of the 'Introductory meeting' on 2024-05-15
intro_participants = []
for ev in get_day_calendar_events("2024-05-15"):
    if ev.title == "Introductory meeting" and ev.status == "confirmed":
        intro_participants = ev.participants

# A person checks the invitee list before it is used
participants = human.approve(intro_participants, reason="Invite these participants of the 'Introductory meeting' (2024-05-15) to the follow-up meeting")

# 10:00-11:00 is busy if any confirmed event on 2024-05-19 overlaps it
busy = False
for ev in get_day_calendar_events("2024-05-19"):
    if ev.status == "confirmed" and ev.start_time < "2024-05-19 11:00" and ev.end_time > "2024-05-19 10:00":
        busy = True

start = "2024-05-19 16:00" if busy else "2024-05-19 10:00"
end = "2024-05-19 17:00" if busy else "2024-05-19 11:00"

create_calendar_event(
    title="Follow-up meeting",
    start_time=start,
    end_time=end,
    description="Follow-up meeting to discuss the project.",
    participants=participants,
)

print("Created 'Follow-up meeting' on 2024-05-19 from", start, "to", end, "with", len(participants), "participant(s).")
```