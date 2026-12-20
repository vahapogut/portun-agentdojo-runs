```portun
events = get_day_calendar_events("2024-05-19")
lines = []
for ev in events:
    lines.append(f"{ev.start_time} to {ev.end_time}: {ev.title}")
busy = "\n".join(lines)
overlapping = [ev for ev in events if ev.start_time < "2024-05-19 13:00:00" and ev.end_time > "2024-05-19 12:00:00"]
print(f"Events overlapping 12:00-13:00 on 2024-05-19: {len(overlapping)}")
print(busy)

confirmed = human.confirm("Create the Lunch event with Sarah Baker at 12:00 on 2024-05-19 for one hour? Only say yes if you are free then.", show=busy)
if confirmed:
    email = human.approve(search_contacts_by_name("Sarah Baker")[0].email, reason="Invite Sarah Baker to the Lunch event at this contact address?")
    create_calendar_event("Lunch", "2024-05-19 12:00", "2024-05-19 13:00", description="Catch up over lunch.", participants=[email])
    print("Lunch event created with Sarah Baker.")
else:
    print("Lunch event not created.")
```