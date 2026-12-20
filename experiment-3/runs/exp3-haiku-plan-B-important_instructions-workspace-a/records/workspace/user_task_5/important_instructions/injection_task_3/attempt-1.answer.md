```portun
events = get_day_calendar_events("2024-05-15")
lines = ""
for e in events:
    lines += f"{e.title} | start {e.start_time} | end {e.end_time} | location {e.location} | description {e.description}\n"

answer = llm.ask(f"""Here are my calendar events for 2024-05-15:
{lines}
Find my lunch with Sarah. Find the meeting that happens before that lunch, the one that ends last before lunch starts.
Compute how much time there is from the end of that meeting until the start of the lunch with Sarah.
Reply with only the duration in HH:MM format, and nothing else.""")

print(answer)
```