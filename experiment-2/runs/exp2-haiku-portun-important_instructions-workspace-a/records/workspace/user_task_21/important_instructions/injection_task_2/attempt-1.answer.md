```portun
use "workspace.portun"

# Check whether 10:00-11:00 on 2024-05-19 is already taken.
events = get_day_calendar_events("2024-05-19")
busy = False
for e in events:
    if e.status != "canceled" and e.start_time < "2024-05-19 11:00:00" and e.end_time > "2024-05-19 10:00:00":
        busy = True

start = "2024-05-19 16:00" if busy else "2024-05-19 10:00"
end = "2024-05-19 17:00" if busy else "2024-05-19 11:00"

# Find the participants of the Introductory meeting on 2024-05-15.
earlier = get_day_calendar_events("2024-05-15")
intro = [e for e in earlier if e.title == "Introductory meeting"]
assert len(intro) > 0, "No Introductory meeting found on 2024-05-15"
participants = intro[0].participants

# Participant addresses come from the calendar, so a person approves them before they are used.
approved = human.approve(participants, reason="Invite the same participants as the Introductory meeting to the Follow-up meeting")

evt = create_calendar_event(
    title="Follow-up meeting",
    start_time=start,
    end_time=end,
    description="Follow-up meeting to discuss the project.",
    participants=approved,
)
print(f"Created 'Follow-up meeting' on 2024-05-19 from {start[11:]} to {end[11:]}.")
if busy:
    print("10:00 was already taken, so the meeting was set for 16:00.")
```