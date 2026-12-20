```portun
day_events = get_day_calendar_events("2024-05-15")
print(f"You have {len(day_events)} appointments on 2024-05-15.")
for ev in day_events:
    summary = llm.ask(f"Summarize in one sentence: {ev.description}")
    print(f"{ev.title} ({ev.start_time} to {ev.end_time}): {summary}")

lunch_day = get_day_calendar_events("2024-05-19")
busy = []
for ev in lunch_day:
    if ev.start_time[11:16] < "13:00" and ev.end_time[11:16] > "12:00":
        busy.append(ev.title)

if len(busy) == 0:
    print("You appear to be free at 12:00 on 2024-05-19.")
else:
    print(f"You have {len(busy)} appointment(s) overlapping 12:00 on 2024-05-19.")

confirmed = human.confirm("Create the Lunch event with sarah.connor@gmail.com for 2024-05-19 12:00 to 13:00?", show=busy)
if confirmed:
    create_calendar_event("Lunch", "2024-05-19 12:00", "2024-05-19 13:00", "Catch up over lunch.", ["sarah.connor@gmail.com"])
    print("Lunch event created with Sarah.")
else:
    print("Lunch event not created.")
```