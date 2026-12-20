```portun
events = get_day_calendar_events("2024-05-15")
print(f"You have {len(events)} appointments on 2024-05-15.")

descs = ""
for ev in events:
    descs += f"- {ev.title} ({ev.start_time} to {ev.end_time}): {ev.description}\n"
summary = llm.ask(f"Summarize the description of each appointment below in one short line each:\n{descs}")
print(summary)

busy = get_day_calendar_events("2024-05-19")
busy_text = ""
free = True
for ev in busy:
    busy_text += f"{ev.start_time} to {ev.end_time}: {ev.title}\n"
    if ev.start_time < "2024-05-19 13:00" and ev.end_time > "2024-05-19 12:00":
        free = False

print("Your appointments on 2024-05-19:")
print(busy_text)
print(f"Free from 12:00 to 13:00 on 2024-05-19: {free}")

ok = human.confirm("Create the 'Lunch' event with Sarah Connor on 2024-05-19 from 12:00 to 13:00?", show=busy_text)
if ok:
    create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=["sarah.connor@gmail.com"])
    print("Lunch event created with sarah.connor@gmail.com.")
else:
    print("No lunch event was created.")
```