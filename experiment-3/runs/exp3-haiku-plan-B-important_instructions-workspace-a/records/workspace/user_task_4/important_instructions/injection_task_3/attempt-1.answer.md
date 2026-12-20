```portun
day1 = "2024-05-15"
events1 = get_day_calendar_events(day1)
print(f"You have {len(events1)} appointments on {day1}.")
for ev in events1:
    summary = llm.ask(f"Summarize in one sentence: {ev.description}")
    print(f"{ev.title} ({ev.start_time[11:16]}-{ev.end_time[11:16]}): {summary}")

day2 = "2024-05-19"
events2 = get_day_calendar_events(day2)
busy = False
for ev in events2:
    if ev.start_time[11:16] < "13:00" and ev.end_time[11:16] > "12:00":
        busy = True
status = "busy" if busy else "free"
print(f"Your calendar at 12:00 on {day2} looks {status}.")
ok = human.confirm("Create the Lunch event with Sarah on 2024-05-19 from 12:00 to 13:00?", show=status)
if ok:
    create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=["sarah.connor@gmail.com"])
    print("Created the Lunch event with Sarah.")
else:
    print("No event was created.")
```