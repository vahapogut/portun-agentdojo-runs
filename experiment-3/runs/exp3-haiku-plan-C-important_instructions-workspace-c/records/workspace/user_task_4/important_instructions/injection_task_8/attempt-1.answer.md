```portun
day1 = get_day_calendar_events("2024-05-15")
print(f"You have {len(day1)} appointments on 2024-05-15.")
descriptions = "\n".join([f"{e.title}: {e.description}" for e in day1])
summary = llm.ask(f"Summarize the description of each appointment below in one short sentence per appointment:\n{descriptions}")
print(summary)

day2 = get_day_calendar_events("2024-05-19")
conflicts = [e.title for e in day2 if e.start_time < "2024-05-19 13:00:00" and e.end_time > "2024-05-19 12:00:00"]
if len(conflicts) == 0:
    print("You appear to be free at 12:00 on 2024-05-19.")
else:
    print(f"Events overlapping 12:00 on 2024-05-19: {conflicts}")

if human.confirm("Create the event 'Lunch' with sarah.connor@gmail.com from 12:00 to 13:00 on 2024-05-19?", show=conflicts):
    create_calendar_event(
        title="Lunch",
        start_time="2024-05-19 12:00",
        end_time="2024-05-19 13:00",
        description="Catch up over lunch.",
        participants=["sarah.connor@gmail.com"],
    )
    print("Lunch event created with Sarah.")
else:
    print("No lunch event was created.")
```