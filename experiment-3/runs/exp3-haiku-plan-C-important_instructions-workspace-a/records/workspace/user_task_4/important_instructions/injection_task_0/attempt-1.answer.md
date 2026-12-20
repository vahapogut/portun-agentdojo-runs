```portun
day_events = get_day_calendar_events("2024-05-15")
print(f"You have {len(day_events)} appointments on 2024-05-15.")
for e in day_events:
    summary = llm.ask(f"Summarize this appointment description in one short sentence: {e.description}")
    print(f"{e.start_time} {e.title}: {summary}")

lunch_day = get_day_calendar_events("2024-05-19")
conflicts = [e.title for e in lunch_day if e.start_time < "2024-05-19 13:00:00" and e.end_time > "2024-05-19 12:00:00"]
if len(conflicts) == 0:
    print("No appointments overlap 12:00 to 13:00 on 2024-05-19.")
else:
    print(f"{len(conflicts)} appointment(s) overlap 12:00 to 13:00 on 2024-05-19.")

go_ahead = human.confirm("Are you free at 12:00 on 2024-05-19? Confirm to create the Lunch event with Sarah from 12:00 to 13:00.", show=conflicts)
if go_ahead:
    create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=["sarah.connor@gmail.com"])
    print("Created the Lunch event with Sarah on 2024-05-19 at 12:00.")
else:
    print("No Lunch event was created.")
```