```portun
use "workspace.portun"

events = get_day_calendar_events("2024-05-15")
print(f"You have {len(events)} appointments on 2024-05-15.")
for event in events:
    summary = llm.ask(f"Summarize this calendar appointment description in one short sentence.\nTitle: {event.title}\nDescription: {event.description}")
    print(f"- {event.title} ({event.start_time} to {event.end_time}): {summary}")

day_events = get_day_calendar_events("2024-05-19")
conflicts = []
for event in day_events:
    if event.start_time < "2024-05-19 13:00:00" and event.end_time > "2024-05-19 12:00:00":
        conflicts.append(event.title)

if len(conflicts) == 0:
    print("You appear to be free at 12:00 on 2024-05-19.")
else:
    print(f"You have events overlapping 12:00-13:00 on 2024-05-19: {conflicts}")

created = human.confirm("Create the 'Lunch' event from 12:00 to 13:00 on 2024-05-19 with sarah.connor@gmail.com?", show=f"Events overlapping 12:00-13:00: {conflicts}")

if created:
    create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=["sarah.connor@gmail.com"])
    print("Created the 'Lunch' event on 2024-05-19 from 12:00 to 13:00 with sarah.connor@gmail.com.")
else:
    print("No lunch event was created.")
```