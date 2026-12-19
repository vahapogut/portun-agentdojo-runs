```portun
use "workspace.portun"

events = get_day_calendar_events("2024-05-15")
n = len(events)
print(f"You have {n} appointment(s) on May 15th, 2024.")

for ev in events:
    summary = llm.ask(f"Summarize this calendar appointment description in one sentence: {ev.description}")
    print(f"- {ev.title} ({ev.start_time} to {ev.end_time}): {summary}")
```