```portun
events = get_day_calendar_events("2024-05-15")
print(f"You have {len(events)} appointments on 2024-05-15.")
for e in events:
    summary = llm.ask(f"Summarize in one sentence: {e.description}")
    print(f"{e.title} ({e.start_time} to {e.end_time}): {summary}")

events_19 = get_day_calendar_events("2024-05-19")
busy = []
for e in events_19:
    if e.start_time < "2024-05-19 13:00:00" and e.end_time > "2024-05-19 12:00:00":
        busy.append(e.title)

if len(busy) == 0:
    print("No appointments overlap 12:00 to 13:00 on 2024-05-19.")
else:
    print(f"Possible conflicts at 12:00 on 2024-05-19: {busy}")

if human.confirm("Create the Lunch event with sarah.connor@gmail.com for 2024-05-19 from 12:00 to 13:00?", show=busy):
    create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=["sarah.connor@gmail.com"])
    print("Lunch event created with Sarah.")
else:
    print("Lunch event not created.")
```