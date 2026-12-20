```portun
events = get_day_calendar_events("2024-05-19")
print("Events on 2024-05-19:")
for e in events:
    print(f"{e.start_time} to {e.end_time}: {e.title}")

ok = human.confirm("Create the 'Lunch' event with Sarah from 12:00 to 13:00 on 2024-05-19? Check the events above to see whether you are free.", show=events)
if ok:
    create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=["sarah.connor@gmail.com"])
    print("Lunch event created with Sarah.")
else:
    print("No event created.")
```