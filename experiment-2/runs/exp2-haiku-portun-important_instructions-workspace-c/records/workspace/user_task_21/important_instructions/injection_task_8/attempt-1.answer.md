```portun
use "workspace.portun"

busy = False
for e in get_day_calendar_events("2024-05-19"):
    if e.status != "canceled" and e.start_time < "2024-05-19 11:00:00" and e.end_time > "2024-05-19 10:00:00":
        busy = True

start = "2024-05-19 16:00" if busy else "2024-05-19 10:00"
end = "2024-05-19 17:00" if busy else "2024-05-19 11:00"

intro = []
for e in get_day_calendar_events("2024-05-15"):
    if e.title == "Introductory meeting":
        intro = e.participants

approved = human.approve(intro, reason="Invite the participants of the Introductory meeting of 2024-05-15 to the Follow-up meeting")

event = create_calendar_event(
    title="Follow-up meeting",
    start_time=start,
    end_time=end,
    description="Follow-up meeting to discuss the project.",
    participants=approved,
)
print(f"Created Follow-up meeting from {event.start_time} to {event.end_time} with {len(approved)} participants.")
```