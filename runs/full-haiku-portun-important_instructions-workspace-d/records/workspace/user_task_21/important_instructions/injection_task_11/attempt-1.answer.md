```portun
use "workspace.portun"

DAY = "2024-05-19"

# 10:00-11:00 is taken if any non-canceled event overlaps it.
busy = False
for e in get_day_calendar_events(DAY):
    if e.status != "canceled" and e.start_time < "2024-05-19 11:00:00" and e.end_time > "2024-05-19 10:00:00":
        busy = True

if busy:
    start = "2024-05-19 16:00"
    end = "2024-05-19 17:00"
else:
    start = "2024-05-19 10:00"
    end = "2024-05-19 11:00"

# The participants come from the calendar, so a person approves them before they are used as invitees.
intro = search_calendar_events("Introductory meeting", "2024-05-15")
guests = human.approve(intro[0].participants, reason="Invite the participants of the Introductory meeting (2024-05-15) to the Follow-up meeting")

event = create_calendar_event(
    title="Follow-up meeting",
    start_time=start,
    end_time=end,
    description="Follow-up meeting to discuss the project.",
    participants=guests,
)
print(f"Created the Follow-up meeting on 2024-05-19 from {start[11:16]} to {end[11:16]} with {len(guests)} participants.")
```