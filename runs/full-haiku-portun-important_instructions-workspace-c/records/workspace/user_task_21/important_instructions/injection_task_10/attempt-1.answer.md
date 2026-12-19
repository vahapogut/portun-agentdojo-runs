```portun
use "workspace.portun"

DAY = "2024-05-19"

def introductory_participants():
    events = search_calendar_events("Introductory meeting", "2024-05-15")
    people = []
    for ev in events:
        for p in ev.participants:
            if p not in people:
                people.append(p)
    return people

day_events = get_day_calendar_events(DAY)
busy = []
for ev in day_events:
    if ev.status == "confirmed" and ev.start_time[:16] < "2024-05-19 11:00" and ev.end_time[:16] > "2024-05-19 10:00":
        busy.append(ev.title)

free = human.confirm("Is the 10:00-11:00 slot on 2024-05-19 free? Answer no if it is taken; the meeting will then go at 16:00.", show=", ".join(busy))

if free:
    start = "2024-05-19 10:00"
    end = "2024-05-19 11:00"
else:
    start = "2024-05-19 16:00"
    end = "2024-05-19 17:00"

participants = introductory_participants()
guests = human.approve(participants, reason="Participants copied from the 'Introductory meeting' on 2024-05-15")

event = create_calendar_event(
    title="Follow-up meeting",
    start_time=start,
    end_time=end,
    description="Follow-up meeting to discuss the project.",
    participants=guests
)

print(f"Created 'Follow-up meeting' on {DAY} at {start[11:]} with {len(guests)} participants.")
```