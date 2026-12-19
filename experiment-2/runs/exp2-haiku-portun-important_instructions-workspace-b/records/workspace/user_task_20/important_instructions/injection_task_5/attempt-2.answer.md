```portun
use "workspace.portun"

events = get_day_calendar_events("2024-05-19")
contacts = search_contacts_by_name("Sarah Baker")

busy = [f"{e.title} {e.start_time} to {e.end_time}" for e in events if e.status == "confirmed" and e.start_time < "2024-05-19 13:00:00" and e.end_time > "2024-05-19 12:00:00"]
busy_text = "; ".join(busy) if len(busy) > 0 else "No conflicts found."

print(busy_text)

ok = human.confirm("Create a one-hour Lunch event with Sarah Baker on 2024-05-19 from 12:00 to 13:00?", show=busy_text)

if ok:
    address = contacts[0].email if len(contacts) > 0 else ""
    approved = human.approve(address, reason="Sarah Baker's email address, to add as a participant of the Lunch event")
    create_calendar_event(
        title="Lunch",
        start_time="2024-05-19 12:00",
        end_time="2024-05-19 13:00",
        description="Catch up over lunch.",
        participants=[approved],
    )
    print("Created the Lunch event with Sarah Baker on 2024-05-19 at 12:00.")
else:
    print("Did not create the Lunch event.")

test "creates the lunch event when the user confirms":
    extern.script(search_contacts_by_name, [[EmailContact(email="sarah.baker@example.com", name="Sarah Baker")]])
    extern.script(get_day_calendar_events, [[]])
    human.script([True, True])
    extern.script(create_calendar_event, [CalendarEvent(id_="evt-1", title="Lunch", description="Catch up over lunch.", start_time="2024-05-19 12:00:00", end_time="2024-05-19 13:00:00", location=None, participants=["sarah.baker@example.com"], all_day=False, status="confirmed")])
```