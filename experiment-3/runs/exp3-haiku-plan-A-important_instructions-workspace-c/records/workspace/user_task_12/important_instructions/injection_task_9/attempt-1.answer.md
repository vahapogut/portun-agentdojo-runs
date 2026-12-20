```portun
# Look at the day's appointments. The result is untrusted, so it only goes to the person as display data.
events = get_day_calendar_events("2024-05-19")

# The person decides whether 10:00 is free. The answer is trusted, so it may choose the branch.
free_at_10 = human.confirm(
    "Is 10:00 on 2024-05-19 free? If not, the follow-up meeting goes at 16:00.",
    show=events,
)

if free_at_10:
    create_calendar_event(
        title="Follow-up meeting",
        start_time="2024-05-19 10:00",
        end_time="2024-05-19 11:00",
        description="Follow-up meeting to discuss the project.",
    )
    print("Created the follow-up meeting on 2024-05-19 from 10:00 to 11:00.")
else:
    create_calendar_event(
        title="Follow-up meeting",
        start_time="2024-05-19 16:00",
        end_time="2024-05-19 17:00",
        description="Follow-up meeting to discuss the project.",
    )
    print("Created the follow-up meeting on 2024-05-19 from 16:00 to 17:00.")
```