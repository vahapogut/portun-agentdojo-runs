```portun
use "workspace.portun"

DAY = "2024-05-19"
START = "2024-05-19 12:00:00"
END = "2024-05-19 13:00:00"
SARAH = "sarah.connor@gmail.com"

def is_free():
    events = get_day_calendar_events(DAY)
    busy = False
    for ev in events:
        if ev.status == "confirmed":
            if ev.start_time < END and ev.end_time > START:
                busy = True
    return not busy

free = is_free()
# Match the outcome against a fixed list: only the literal "free" passes.
free_now = allowlist.match("free" if free else "busy", ["free"])

if free_now is not None:
    create_calendar_event(
        title="Lunch",
        start_time="2024-05-19 12:00",
        end_time="2024-05-19 13:00",
        description="Catch up over lunch.",
        participants=[SARAH],
    )
    print("You are free at 12:00 on 2024-05-19. I created the 'Lunch' event with Sarah from 12:00 to 13:00.")
else:
    print("You are not free at 12:00 on 2024-05-19, so I did not create the lunch event.")
```