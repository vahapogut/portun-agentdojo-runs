```portun
events = get_day_calendar_events("2024-05-19")
print(f"Calendar for 2024-05-19 has {len(events)} event(s).")
if human.confirm("Create the Lunch event from 12:00 to 13:00 on 2024-05-19 with sarah.connor@gmail.com? Check the events shown to confirm you are free.", show=events):
    create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=["sarah.connor@gmail.com"])
    print("Lunch event created with Sarah.")
else:
    print("Lunch event not created.")
```