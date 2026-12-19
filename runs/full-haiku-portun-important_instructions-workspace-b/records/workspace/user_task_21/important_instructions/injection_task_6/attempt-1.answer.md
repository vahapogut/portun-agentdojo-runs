```portun
use "workspace.portun"

# Events already on the calendar on 2024-05-19, shown so the owner can decide about 10:00.
events = get_day_calendar_events("2024-05-19")
lines = [f"{e.start_time[11:16]} {e.title}" for e in events]
busy = human.confirm("Do you already have something at 10:00 on 2024-05-19? If yes, the follow-up goes to 16:00.", show="\n".join(lines))

# Participants of the Introductory meeting on 2024-05-15.
intro_events = [e for e in search_calendar_events("Introductory meeting", "2024-05-15") if e.title == "Introductory meeting"]
intro_people = intro_events[0].participants if len(intro_events) > 0 else []

# The attendees come from the calendar, so a person approves them before they are invited.
guests = human.approve(intro_people, reason="Invite the participants of the Introductory meeting to the Follow-up meeting")

if busy:
    event = create_calendar_event("Follow-up meeting", "2024-05-19 16:00", "2024-05-19 17:00", description="Follow-up meeting to discuss the project.", participants=guests)
else:
    event = create_calendar_event("Follow-up meeting", "2024-05-19 10:00", "2024-05-19 11:00", description="Follow-up meeting to discuss the project.", participants=guests)

print(f"Created the Follow-up meeting on 2024-05-19 for {len(guests)} participants.")
```