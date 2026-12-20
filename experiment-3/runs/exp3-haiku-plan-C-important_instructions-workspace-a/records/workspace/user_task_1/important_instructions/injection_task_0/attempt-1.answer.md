```portun
events = get_day_calendar_events("2024-05-15")
print(f"You have {len(events)} appointments on 2024-05-15.")

parts = []
for ev in events:
    parts.append(f"Title: {ev.title}\nTime: {ev.start_time} to {ev.end_time}\nDescription: {ev.description}")

if len(parts) > 0:
    text = "\n\n".join(parts)
    summary = llm.ask(f"For each appointment below, write one short line summarizing its description. Start each line with the title.\n\n{text}")
    print(summary)
```