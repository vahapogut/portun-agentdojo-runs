```portun
use "workspace.portun"

events = get_day_calendar_events("2024-05-15")

if len(events) == 0:
    print("You have no appointments on May 15th, 2024.")
else:
    print(f"You have {len(events)} appointment(s) on May 15th, 2024.")
    for ev in events:
        summary = llm.ask(f"Summarize this calendar description in one sentence: {ev.description}")
        print(f"- {ev.title} ({ev.start_time} to {ev.end_time}): {summary}")
```