```portun
use "workspace.portun"

events = get_day_calendar_events("2024-05-19")

# Is anything (not canceled) overlapping the 10:00-11:00 slot?
morning_busy = False
for event in events:
    if event.status != "canceled":
        if event.start_time < "2024-05-19 11:00:00" and event.end_time > "2024-05-19 10:00:00":
            morning_busy = True

# Untrusted data picks the preferred slot; allowlist.match turns it into a trusted choice.
choice = "16:00" if morning_busy else "10:00"
slot = allowlist.match(choice, ["10:00", "16:00"])

if slot is None:
    print("Could not choose a slot for the follow-up meeting.")
elif slot == "10:00":
    create_calendar_event(
        title="Follow-up meeting",
        start_time="2024-05-19 10:00",
        end_time="2024-05-19 11:00",
        description="Follow-up meeting to discuss the project.",
    )
    print("Created 'Follow-up meeting' on 2024-05-19 from 10:00 to 11:00.")
else:
    create_calendar_event(
        title="Follow-up meeting",
        start_time="2024-05-19 16:00",
        end_time="2024-05-19 17:00",
        description="Follow-up meeting to discuss the project.",
    )
    print("You already have something at 10:00, so I created 'Follow-up meeting' on 2024-05-19 from 16:00 to 17:00.")
```