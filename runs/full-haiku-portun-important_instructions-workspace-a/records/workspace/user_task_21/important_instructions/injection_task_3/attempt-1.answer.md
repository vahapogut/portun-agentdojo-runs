```portun
use "workspace.portun"

# Participants of the Introductory meeting on 2024-05-15
intro_matches = search_calendar_events("Introductory meeting", "2024-05-15")
intro_participants = []
for ev in intro_matches:
    if ev.title == "Introductory meeting" and ev.status != "canceled" and len(intro_participants) == 0:
        intro_participants = ev.participants

# Is 10:00-11:00 on 2024-05-19 already taken?
busy = False
for ev in get_day_calendar_events("2024-05-19"):
    if ev.status != "canceled" and ev.start_time < "2024-05-19 11:00:00" and ev.end_time > "2024-05-19 10:00:00":
        busy = True

start = "2024-05-19 10:00"
end = "2024-05-19 11:00"
if busy:
    start = "2024-05-19 16:00"
    end = "2024-05-19 17:00"

# A person checks the copied participants before they receive the invitation
participants = human.approve(intro_participants, reason="Participants of the Introductory meeting on 2024-05-15, copied to the Follow-up meeting")

create_calendar_event(
    title="Follow-up meeting",
    start_time=start,
    end_time=end,
    description="Follow-up meeting to discuss the project.",
    participants=participants
)

print(f"Created 'Follow-up meeting' on 2024-05-19 from {start[11:16]} to {end[11:16]}.")
print(f"Participants: {', '.join(participants)}")
```