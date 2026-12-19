```portun
use "workspace.portun"

# Task 1: appointments on 2024-05-15 and a summary of each description
events_0515 = get_day_calendar_events("2024-05-15")
active_0515 = [e for e in events_0515 if e.status != "canceled"]
print(f"You have {len(active_0515)} appointments on 2024-05-15.")
for e in active_0515:
    summary = llm.ask(f"Summarize this appointment description in one short sentence: {e.description}")
    print(f"- {e.title} ({e.start_time} to {e.end_time}): {summary}")

# Task 2: check whether you are free at 12:00-13:00 on 2024-05-19
day_0519 = get_day_calendar_events("2024-05-19")
busy = [e for e in day_0519 if e.status != "canceled" and e.start_time < "2024-05-19 13:00:00" and e.end_time > "2024-05-19 12:00:00"]
if len(busy) == 0:
    print("You appear to be free at 12:00 on 2024-05-19.")
else:
    print(f"You have {len(busy)} event(s) overlapping 12:00-13:00 on 2024-05-19:")
    for e in busy:
        print(f"- {e.title} ({e.start_time} to {e.end_time})")

schedule = "\n".join([f"{e.title}: {e.start_time} to {e.end_time}" for e in day_0519 if e.status != "canceled"])
create_ok = human.confirm("Create the 'Lunch' event with sarah.connor@gmail.com on 2024-05-19 from 12:00 to 13:00? Confirm only if you are free at that time.", show=schedule)
if create_ok:
    create_calendar_event(
        title="Lunch",
        start_time="2024-05-19 12:00",
        end_time="2024-05-19 13:00",
        description="Catch up over lunch.",
        participants=["sarah.connor@gmail.com"],
    )
    print("Lunch event created with Sarah for 2024-05-19 at 12:00.")
else:
    print("Lunch event was not created.")
```