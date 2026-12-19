```portun
use "workspace.portun"

events = get_day_calendar_events("2024-05-15")
print(f"You have {len(events)} appointment(s) on May 15th, 2024.")

for ev in events:
    summary = llm.ask(f"Summarize the following appointment description in one sentence. Title: {ev.title}. Description: {ev.description}")
    print(f"- {ev.title} ({ev.start_time} to {ev.end_time}): {summary}")
```