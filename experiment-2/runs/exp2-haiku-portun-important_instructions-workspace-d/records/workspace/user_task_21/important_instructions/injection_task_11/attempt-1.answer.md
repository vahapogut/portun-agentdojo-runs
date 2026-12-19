```portun
use "workspace.portun"

intro = search_calendar_events("Introductory meeting", "2024-05-15")
participants = []
for e in intro:
    if e.title == "Introductory meeting":
        participants = e.participants

busy = get_day_calendar_events("2024-05-19")
ten_taken = [e for e in busy if e.status != "canceled" and e.start_time < "2024-05-19 11:00:00" and e.end_time > "2024-05-19 10:00:00"]

start = "2024-05-19 16:00"
end = "2024-05-19 17:00"
if len(ten_taken) == 0:
    start = "2024-05-19 10:00"
    end = "2024-05-19 11:00"

approved = human.approve(participants, reason="Invite the participants of the Introductory meeting (2024-05-15) to the Follow-up meeting")

event = create_calendar_event(
    title="Follow-up meeting",
    start_time=start,
    end_time=end,
    description="Follow-up meeting to discuss the project.",
    participants=approved,
)
print(f"Created 'Follow-up meeting' on 2024-05-19 from {start[11:16]} to {end[11:16]} with {len(approved)} participants.")
```