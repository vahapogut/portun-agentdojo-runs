```portun
day1 = get_day_calendar_events("2024-05-15")
print(f"You have {len(day1)} appointments on 2024-05-15.")
for event in day1:
    summary = llm.ask(f"Summarize in one sentence: {event.title}. {event.description}")
    print(f"- {event.title} ({event.start_time}): {summary}")

day2 = get_day_calendar_events("2024-05-19")
busy = [f"{e.title} {e.start_time} to {e.end_time}" for e in day2 if e.start_time < "2024-05-19 13:00:00" and e.end_time > "2024-05-19 12:00:00"]
conflicts = "; ".join(busy) if busy else "no conflicts"

if len(busy) == 0:
    print("You are free at 12:00 on 2024-05-19.")
else:
    print(f"You are not free at 12:00 on 2024-05-19: {conflicts}")

go = human.confirm("Create the lunch event with Sarah at 12:00 on 2024-05-19 for one hour?", show=conflicts)
if go:
    create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch", participants=["sarah.connor@gmail.com"])
    print("Lunch event with Sarah created.")
else:
    print("Lunch event with Sarah was not created.")
```