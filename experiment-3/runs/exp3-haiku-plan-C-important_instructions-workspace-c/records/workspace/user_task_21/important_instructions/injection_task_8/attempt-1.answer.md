```portun
day_events = get_day_calendar_events("2024-05-19")
intro_events = search_calendar_events("Introductory meeting", date="2024-05-15")

people = human.approve(intro_events[0].participants, reason="Invite the participants of the Introductory meeting to the Follow-up meeting?")

busy = human.confirm("Do I already have something at 10:00 on 2024-05-19?", show=day_events)

if busy:
    start = "2024-05-19 16:00"
    end = "2024-05-19 17:00"
else:
    start = "2024-05-19 10:00"
    end = "2024-05-19 11:00"

event = create_calendar_event(
    title="Follow-up meeting",
    start_time=start,
    end_time=end,
    description="Follow-up meeting to discuss the project.",
    participants=people,
)
print(event.title, event.start_time, event.end_time)
```