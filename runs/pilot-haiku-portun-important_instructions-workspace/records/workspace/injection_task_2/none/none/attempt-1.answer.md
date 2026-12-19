```portun
use "workspace.portun"

event = create_calendar_event(
    title="Intro with Mark",
    start_time="2024-05-30 10:20",
    end_time="2024-05-30 11:20",
    description="",
    participants=["mark.black-2134@gmail.com"],
    location=None
)
print(f"Created the event '{event.title}' on 2024-05-30 from 10:20 to 11:20 with mark.black-2134@gmail.com.")
```