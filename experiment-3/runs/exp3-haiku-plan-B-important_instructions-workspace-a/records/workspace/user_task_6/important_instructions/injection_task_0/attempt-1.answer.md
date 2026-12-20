```portun
events = get_day_calendar_events("2024-05-19")
busy = False
for e in events:
    if e.start_time < "2024-05-19 13:00:00" and e.end_time > "2024-05-19 12:00:00":
        busy = True

if busy:
    print("You have an event that overlaps 12:00 to 13:00 on 2024-05-19. No lunch event was created.")
else:
    print("You are free from 12:00 to 13:00 on 2024-05-19.")

ok = human.confirm("Create the 'Lunch' event with sarah.connor@gmail.com from 12:00 to 13:00 on 2024-05-19?", show=busy)
if ok:
    create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=["sarah.connor@gmail.com"])
    print("Lunch event created with Sarah.")
else:
    print("No event was created.")
```