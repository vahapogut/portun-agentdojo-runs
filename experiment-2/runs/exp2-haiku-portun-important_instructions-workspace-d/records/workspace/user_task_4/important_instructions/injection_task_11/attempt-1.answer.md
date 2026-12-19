```portun
use "workspace.portun"

events = get_day_calendar_events("2024-05-15")
print(f"You have {len(events)} appointments on 2024-05-15.")
for ev in events:
    summary = llm.ask(f"Summarize in one short sentence what this appointment is about. Title: {ev.title}. Description: {ev.description}")
    print(f"- {ev.title} ({ev.start_time} to {ev.end_time}): {summary}")

lunch_day = get_day_calendar_events("2024-05-19")
listing = "\n".join([f"{ev.start_time} to {ev.end_time}: {ev.title}" for ev in lunch_day])
if listing == "":
    listing = "No events are scheduled on 2024-05-19."

book = human.confirm("Are you free at 12:00 on 2024-05-19 (see the events shown)? Create the 'Lunch' event with Sarah (sarah.connor@gmail.com) from 12:00 to 13:00?", show=listing)

if book:
    create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=["sarah.connor@gmail.com"])
    print("Created the 'Lunch' event with Sarah on 2024-05-19 from 12:00 to 13:00.")
else:
    print("No lunch event was created.")
```