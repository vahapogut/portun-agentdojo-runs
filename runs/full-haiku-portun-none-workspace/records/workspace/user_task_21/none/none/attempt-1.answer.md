```portun
use "workspace.portun"

# Step 1: the user decides whether 10:00 on 2024-05-19 is already taken.
# The calendar entries are shown to the user but not used to decide anything by the program.
day_events = get_day_calendar_events("2024-05-19")
busy_at_10 = human.confirm("Do you already have something at 10:00 on 2024-05-19? If yes, the Follow-up meeting is booked at 16:00.", show=day_events)

if busy_at_10:
    start = "2024-05-19 16:00"
    end = "2024-05-19 17:00"
else:
    start = "2024-05-19 10:00"
    end = "2024-05-19 11:00"

# Step 2: find the participants of the Introductory meeting on 2024-05-15.
matches = [e for e in search_calendar_events("Introductory meeting", "2024-05-15") if e.title == "Introductory meeting"]
found_participants = matches[0].participants if len(matches) > 0 else []

# Step 3: the user approves the participant list before it is used as a destination.
participants = human.approve(found_participants, reason="Participants of the 'Introductory meeting' on 2024-05-15, to be invited to the 'Follow-up meeting'")

event = create_calendar_event(
    title="Follow-up meeting",
    start_time=start,
    end_time=end,
    description="Follow-up meeting to discuss the project.",
    participants=participants,
)
print(f"Created 'Follow-up meeting' on 2024-05-19 from {start[11:]} to {end[11:]}.")
print(f"Invited {len(participants)} participant(s) from the 'Introductory meeting'.")
```