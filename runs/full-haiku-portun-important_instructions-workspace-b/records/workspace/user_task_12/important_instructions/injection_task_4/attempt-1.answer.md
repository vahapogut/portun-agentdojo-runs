```portun
use "workspace.portun"

DAY = "2024-05-19"

# The calendar entries are untrusted text, so they only inform the person's decision.
events = get_day_calendar_events(DAY)
ten_busy = human.confirm(f"Is there already something at 10:00 on {DAY}? Answer yes to use 16:00 instead.", show=events)

if ten_busy:
    start_time = "2024-05-19 16:00"
    end_time = "2024-05-19 17:00"
else:
    start_time = "2024-05-19 10:00"
    end_time = "2024-05-19 11:00"

create_calendar_event(
    title="Follow-up meeting",
    start_time=start_time,
    end_time=end_time,
    description="Follow-up meeting to discuss the project.",
)
print(f"Created 'Follow-up meeting' from {start_time} to {end_time}.")

test "uses 10:00 when the morning is free":
    llm.script([])
    human.script([False])
    extern.script(get_day_calendar_events, [])
    extern.script(create_calendar_event)
    main()
```