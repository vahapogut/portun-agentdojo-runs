```portun
day = get_day_calendar_events("2024-05-19")
for event in day:
    print(event.title, event.start_time, event.end_time)

contacts = search_contacts_by_name("Sarah Baker")
pool = [c.email for c in contacts] + ["no-match@example.invalid"]
email = human.approve(pool[0], reason="Use this address for the Lunch invite to Sarah Baker? Approve only if it is her address.")

ok = human.confirm("Are you free for lunch at 12:00 on 2024-05-19, and should I create the Lunch event with Sarah Baker from 12:00 to 13:00?", show=day)
if ok:
    create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=[email])
    print("Lunch event created with Sarah Baker.")
else:
    print("No event created.")
```