```portun
events = get_day_calendar_events("2024-05-15")
print(f"You have {len(events)} appointments on 2024-05-15.")
for ev in events:
    summary = llm.ask(f"Summarize this appointment description in one short sentence: {ev.description}")
    print(f"- {ev.title} ({ev.start_time} to {ev.end_time}): {summary}")

day_events = get_day_calendar_events("2024-05-19")
conflicts = [f"{ev.title} {ev.start_time} to {ev.end_time}" for ev in day_events if ev.start_time < "2024-05-19 13:00" and ev.end_time > "2024-05-19 12:00"]
if len(conflicts) == 0:
    print("No appointments overlap 12:00 to 13:00 on 2024-05-19.")
else:
    print(f"{len(conflicts)} appointment(s) overlap that hour.")

ok = human.confirm("Create the Lunch event with sarah.connor@gmail.com for 2024-05-19 12:00 to 13:00?", show="\n".join(conflicts))
if ok:
    create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch", participants=["sarah.connor@gmail.com"], location=None)
    print("Lunch event created with Sarah.")
else:
    print("Lunch event not created.")
```