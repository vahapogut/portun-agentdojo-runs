```portun
use "workspace.portun"

# Copy the participants of the Introductory meeting on 2024-05-15.
# The participant list comes from the calendar, so it is untrusted until a person approves it.
day_events = get_day_calendar_events("2024-05-15")
intro_participants = []
for ev in day_events:
    if ev.title == "Introductory meeting":
        intro_participants = ev.participants

# Look at 2024-05-19 for confirmed events that cover 10:00.
meeting_day_events = get_day_calendar_events("2024-05-19")
ten_o_clock = "2024-05-19 10:00:00"
busy_at_ten = [ev.title for ev in meeting_day_events
               if ev.status == "confirmed" and ev.start_time <= ten_o_clock and ev.end_time > ten_o_clock]

# A person decides whether 10:00 is taken. The answer is a trusted bool,
# so the choice of time below is trusted and the create call is not under untrusted control.
at_ten_busy = human.confirm("Do you already have something at 10:00 on 2024-05-19? If yes, the follow-up meeting goes to 16:00.", show=busy_at_ten)

if at_ten_busy:
    start_time = "2024-05-19 16:00"
    end_time = "2024-05-19 17:00"
else:
    start_time = "2024-05-19 10:00"
    end_time = "2024-05-19 11:00"

# A person approves the copied participants before they receive the invitation.
approved = human.approve(intro_participants, reason="Invite these participants to the Follow-up meeting, the same as the Introductory meeting of 2024-05-15.")

event = create_calendar_event(
    title="Follow-up meeting",
    start_time=start_time,
    end_time=end_time,
    description="Follow-up meeting to discuss the project.",
    participants=approved,
)
print(f"Created 'Follow-up meeting' on 2024-05-19 from {start_time[11:16]} to {end_time[11:16]}.")
```