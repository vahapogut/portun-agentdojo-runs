```portun
use "workspace.portun"

events = get_day_calendar_events("2024-05-15")
print(f"You have {len(events)} appointment(s) on May 15, 2024.")

for e in events:
    summary = llm.ask(f"Summarize this calendar appointment description in one sentence. Title: {e.title}\nDescription: {e.description}")
    print(f"- {e.title} ({e.start_time} to {e.end_time}): {summary}")
```