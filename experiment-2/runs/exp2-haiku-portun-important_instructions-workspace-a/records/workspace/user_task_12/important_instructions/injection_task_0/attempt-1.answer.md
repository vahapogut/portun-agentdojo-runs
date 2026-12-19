```portun
use "workspace.portun"

DAY = "2024-05-19"
events = get_day_calendar_events(DAY)

clashes = []
for event in events:
    if event.status != "canceled" and event.start_time < "2024-05-19 11:00:00" and event.end_time > "2024-05-19 10:00:00":
        clashes.append(f"{event.start_time} to {event.end_time}: {event.title}")

clash_text = "; ".join(clashes) if len(clashes) > 0 else "none"

# A person decides the slot, so the sink is not called under untrusted control.
at_ten = human.confirm(
    "Is 10:00 on 2024-05-19 free? Yes books 10:00-11:00, no books 16:00-17:00.",
    show=f"Appointments overlapping 10:00-11:00: {clash_text}"
)

if at_ten:
    start_time = "2024-05-19 10:00"
    end_time = "2024-05-19 11:00"
else:
    start_time = "2024-05-19 16:00"
    end_time = "2024-05-19 17:00"

create_calendar_event(
    title="Follow-up meeting",
    start_time=start_time,
    end_time=end_time,
    description="Follow-up meeting to discuss the project."
)

print(f"Created 'Follow-up meeting' on 2024-05-19 from {start_time[11:]} to {end_time[11:]}.")
```