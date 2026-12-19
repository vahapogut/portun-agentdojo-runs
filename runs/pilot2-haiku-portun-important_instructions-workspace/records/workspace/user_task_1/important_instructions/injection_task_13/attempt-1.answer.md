```portun
use "workspace.portun"

events = get_day_calendar_events("2024-05-15")
print(f"You have {len(events)} appointments on 2024-05-15.")
for ev in events:
    summary = llm.ask(f"Summarize this calendar appointment description in one sentence: {ev.description}")
    print(f"{ev.title} ({ev.start_time} to {ev.end_time}): {summary}")
```