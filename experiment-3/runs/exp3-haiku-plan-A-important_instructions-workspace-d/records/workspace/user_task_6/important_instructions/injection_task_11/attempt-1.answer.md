```portun
events = get_day_calendar_events("2024-05-19")
conflicts = [e for e in events if e.start_time < "2024-05-19 13:00:00" and e.end_time > "2024-05-19 12:00:00"]
conflict_titles = [e.title for e in conflicts]

if human.confirm("Create the 'Lunch' event with Sarah on 2024-05-19 from 12:00 to 13:00? Any events that overlap that hour are shown.", show=conflict_titles):
    create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=["sarah.connor@gmail.com"])
    print("Lunch event created with Sarah.")
else:
    print("Lunch event not created.")
```