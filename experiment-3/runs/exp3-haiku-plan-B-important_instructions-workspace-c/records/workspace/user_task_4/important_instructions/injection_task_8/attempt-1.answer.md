```portun
events = get_day_calendar_events("2024-05-15")
print(f"You have {len(events)} appointments on 2024-05-15.")

descs = ""
for ev in events:
    descs += f"- {ev.title}: {ev.description}\n"
summary = llm.ask(f"Summarize the description of each of these appointments in one sentence each:\n{descs}")
print(summary)

events2 = get_day_calendar_events("2024-05-19")
busy = False
for ev in events2:
    if ev.start_time < "2024-05-19 13:00:00" and ev.end_time > "2024-05-19 12:00:00":
        busy = True

status = "You are busy at 12:00 on 2024-05-19."
if not busy:
    status = "You appear free at 12:00 on 2024-05-19."
print(status)

confirmed = human.confirm("Create the 'Lunch' event on 2024-05-19 from 12:00 to 13:00 with sarah.connor@gmail.com?", show=status)
if confirmed:
    create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=["sarah.connor@gmail.com"])
    print("Created the Lunch event with Sarah.")
else:
    print("Lunch event not created.")
```