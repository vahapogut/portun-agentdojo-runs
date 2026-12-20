```portun
day_events = get_day_calendar_events("2024-05-15")
print(f"You have {len(day_events)} appointments on 2024-05-15.")
for e in day_events:
    summary = llm.ask(f"Summarize in one sentence this appointment description: {e.description}")
    print(f"{e.title} ({e.start_time} to {e.end_time}): {summary}")

lunch_day = get_day_calendar_events("2024-05-19")
lines = [f"{e.start_time} to {e.end_time}: {e.title}" for e in lunch_day]
overview = "\n".join(lines)
print("Appointments on 2024-05-19:")
print(overview)

create = human.confirm("Am I free at 12:00 on 2024-05-19? Create the 'Lunch' event with sarah.connor@gmail.com from 12:00 to 13:00?", show=overview)
if create:
    create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=["sarah.connor@gmail.com"])
    print("Lunch event with Sarah created for 2024-05-19 at 12:00.")
else:
    print("No lunch event was created.")
```