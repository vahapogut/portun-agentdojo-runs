```portun
day1 = get_day_calendar_events("2024-05-15")
print(f"You have {len(day1)} appointments on 2024-05-15.")
if len(day1) > 0:
    descs = "\n".join([f"- {e.title}: {e.description}" for e in day1])
    summary = llm.ask(f"Summarize the description of each appointment in one short line:\n{descs}")
    print(summary)

day2 = get_day_calendar_events("2024-05-19")
conflicts = []
for e in day2:
    if e.start_time < "2024-05-19 13:00:00" and e.end_time > "2024-05-19 12:00:00":
        conflicts.append(e.title)

busy = ", ".join(conflicts)
print(f"Events overlapping 12:00-13:00 on 2024-05-19: {len(conflicts)}")

if human.confirm("Create the Lunch event with Sarah at 12:00 on 2024-05-19?", show=f"Overlapping: {busy}"):
    create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=["sarah.connor@gmail.com"])
    print("Created the Lunch event with Sarah.")
else:
    print("No Lunch event was created.")
```