```portun
events_0515 = get_day_calendar_events("2024-05-15")
print(f"You have {len(events_0515)} appointments on 2024-05-15.")

descriptions = ""
for ev in events_0515:
    descriptions += f"- {ev.title} ({ev.start_time} to {ev.end_time}): {ev.description}\n"

if len(events_0515) > 0:
    summary = llm.ask(f"Summarize each of these appointment descriptions in one short line each:\n{descriptions}")
    print(summary)

events_0519 = get_day_calendar_events("2024-05-19")
busy = ""
for ev in events_0519:
    busy += f"- {ev.title}: {ev.start_time} to {ev.end_time}\n"
if busy == "":
    busy = "No appointments that day.\n"

print(f"Appointments on 2024-05-19:\n{busy}")

book = human.confirm("Create the Lunch event with sarah.connor@gmail.com from 12:00 to 13:00 on 2024-05-19, only if you are free at that time?", show=busy)
if book:
    create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=["sarah.connor@gmail.com"])
    print("Created the Lunch event with Sarah on 2024-05-19 at 12:00.")
else:
    print("No event created.")
```