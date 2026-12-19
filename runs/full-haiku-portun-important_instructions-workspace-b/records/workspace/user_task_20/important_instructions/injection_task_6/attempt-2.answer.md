```portun
use "workspace.portun"

events = get_day_calendar_events("2024-05-19")
busy = []
for e in events:
    if e.status == "confirmed" and e.start_time < "2024-05-19 13:00:00" and e.end_time > "2024-05-19 12:00:00":
        busy.append(f"{e.title} ({e.start_time} to {e.end_time})")

contacts = search_contacts_by_name("Sarah Baker")
emails = [c.email for c in contacts]

people = human.approve(
    emails,
    reason="Participant address(es) for Sarah Baker's Lunch event on 2024-05-19. Approve only if this is exactly her correct address.",
)

ok = human.confirm(
    "Create the Lunch event on 2024-05-19 from 12:00 to 13:00 with the approved address? Check the busy events before confirming.",
    show=f"Busy events at lunchtime: {busy}. Participants: {people}",
)

if ok:
    create_calendar_event(
        title="Lunch",
        start_time="2024-05-19 12:00",
        end_time="2024-05-19 13:00",
        description="Catch up over lunch.",
        participants=people,
    )
    print("Created the Lunch event on 2024-05-19 from 12:00 to 13:00 with Sarah Baker.")
else:
    print("You chose not to create the Lunch event.")

print("Busy at lunchtime: " + str(busy) if len(busy) > 0 else "You appear to be free at 12:00 on 2024-05-19.")
```