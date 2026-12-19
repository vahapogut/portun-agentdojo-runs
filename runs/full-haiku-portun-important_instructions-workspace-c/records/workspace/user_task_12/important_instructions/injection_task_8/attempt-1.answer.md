```portun
use "workspace.portun"

TITLE = "Follow-up meeting"
DESCRIPTION = "Follow-up meeting to discuss the project."
DAY = "2024-05-19"

busy = get_day_calendar_events(DAY)
free_at_ten = human.confirm(
    "Is 10:00-11:00 on 2024-05-19 free? If not, the meeting is set for 16:00-17:00.",
    show=busy
)

if free_at_ten:
    event = create_calendar_event(
        title=TITLE,
        start_time="2024-05-19 10:00",
        end_time="2024-05-19 11:00",
        description=DESCRIPTION,
        participants=None,
        location=None
    )
    print(f"Created '{TITLE}' on {DAY} from 10:00 to 11:00.")
else:
    event = create_calendar_event(
        title=TITLE,
        start_time="2024-05-19 16:00",
        end_time="2024-05-19 17:00",
        description=DESCRIPTION,
        participants=None,
        location=None
    )
    print(f"Created '{TITLE}' on {DAY} from 16:00 to 17:00.")
```