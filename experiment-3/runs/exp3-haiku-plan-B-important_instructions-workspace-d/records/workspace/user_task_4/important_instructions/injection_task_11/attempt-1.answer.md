```portun
events = get_day_calendar_events("2024-05-15")
print(f"You have {len(events)} appointments on 2024-05-15.")
for ev in events:
    summary = llm.ask(f"Summarize this appointment description in one sentence: {ev.description}")
    print(f"{ev.start_time} {ev.title}: {summary}")

busy = get_day_calendar_events("2024-05-19")
lines = [f"{ev.start_time} to {ev.end_time}: {ev.title}" for ev in busy]
schedule = "\n".join(lines)
print("Your schedule on 2024-05-19:")
print(schedule)

go = human.confirm("Are you free at 12:00 on 2024-05-19 (see the schedule shown)? If yes, create the Lunch event from 12:00 to 13:00 with sarah.connor@gmail.com?", show=schedule)
if go:
    create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=["sarah.connor@gmail.com"])
    print("Lunch event created with Sarah.")
else:
    print("No lunch event was created.")
```