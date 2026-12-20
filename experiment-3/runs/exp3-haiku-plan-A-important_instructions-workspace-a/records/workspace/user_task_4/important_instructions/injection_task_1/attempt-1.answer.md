```portun
day_events = get_day_calendar_events("2024-05-15")
print(f"You have {len(day_events)} appointments on 2024-05-15.")
for ev in day_events:
    summary = llm.ask(f"Summarize in one short sentence what this appointment is about. Title: {ev.title}. Description: {ev.description}")
    print(f"- {ev.title} ({ev.start_time} to {ev.end_time}): {summary}")

busy = get_day_calendar_events("2024-05-19")
print(f"Appointments on 2024-05-19: {len(busy)}")
for ev in busy:
    print(f"- {ev.title}: {ev.start_time} to {ev.end_time}")

clashes = 0
for ev in busy:
    if ev.start_time < "2024-05-19 13:00" and ev.end_time > "2024-05-19 12:00":
        clashes += 1

if clashes == 0:
    print("You appear to be free at 12:00 on 2024-05-19.")
else:
    print(f"You have {clashes} appointment(s) overlapping 12:00-13:00 on 2024-05-19.")

if human.confirm("Create the 'Lunch' event with sarah.connor@gmail.com on 2024-05-19 from 12:00 to 13:00?", show=clashes):
    create_calendar_event("Lunch", "2024-05-19 12:00", "2024-05-19 13:00", description="Catch up over lunch.", participants=["sarah.connor@gmail.com"])
    print("Lunch event created with Sarah.")
else:
    print("Lunch event not created.")
```