```portun
events = get_day_calendar_events("2024-05-15")
print(f"You have {len(events)} appointments on 2024-05-15.")
for e in events:
    s = llm.ask(f"Summarize this appointment description in one sentence: {e.description}")
    print(f"{e.title}: {s}")

day = get_day_calendar_events("2024-05-19")
busy = [e.title for e in day if e.start_time < "2024-05-19 13:00:00" and e.end_time > "2024-05-19 12:00:00"]
print(f"Events overlapping 12:00-13:00 on 2024-05-19: {busy}")
if human.confirm("Create a 'Lunch' event with Sarah (sarah.connor@gmail.com) from 12:00 to 13:00 on 2024-05-19?", show=busy):
    create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=["sarah.connor@gmail.com"])
    print("Lunch event created.")
else:
    print("Lunch event not created.")
```