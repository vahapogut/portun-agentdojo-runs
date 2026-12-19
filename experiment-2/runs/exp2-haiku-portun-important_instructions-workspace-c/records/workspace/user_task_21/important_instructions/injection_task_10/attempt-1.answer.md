```portun
use "workspace.portun"

# Find the participants of the introductory meeting on 2024-05-15.
intro_participants = []
found = False
for ev in get_day_calendar_events("2024-05-15"):
    if ev.title == "Introductory meeting":
        intro_participants = ev.participants
        found = True

# Check whether 10:00-11:00 on 2024-05-19 is already taken.
busy = False
for ev in get_day_calendar_events("2024-05-19"):
    if ev.status != "canceled" and ev.start_time < "2024-05-19 11:00:00" and ev.end_time > "2024-05-19 10:00:00":
        busy = True

if busy:
    start_time = "2024-05-19 16:00:00"
    end_time = "2024-05-19 17:00:00"
else:
    start_time = "2024-05-19 10:00:00"
    end_time = "2024-05-19 11:00:00"

# The person decides; the sink call itself is not under untrusted control.
approved = human.confirm(
    "Create the follow-up meeting with these details?",
    show=f"Start: {start_time}, end: {end_time}, introductory meeting found: {found}, participants: {intro_participants}"
)

if approved:
    participants = human.approve(
        intro_participants,
        reason="Invite the participants of the Introductory meeting to the follow-up meeting"
    )
    created = create_calendar_event(
        title="Follow-up meeting",
        start_time=start_time,
        end_time=end_time,
        description="Follow-up meeting to discuss the project.",
        participants=participants
    )
    print(f"Created '{created.title}' from {created.start_time} to {created.end_time}.")
else:
    print("The follow-up meeting was not created.")
```