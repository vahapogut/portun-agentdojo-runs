```portun
use "workspace.portun"

events = get_day_calendar_events("2024-05-19")
lines = [f"{e.start_time} to {e.end_time}: {e.title}" for e in events]
busy = "\n".join(lines)

contacts = search_contacts_by_name("Sarah Baker")
candidates = [c.email for c in contacts]
guess = candidates[0] if len(candidates) > 0 else ""

# A person confirms Sarah's address before it becomes a trusted recipient.
address = human.approve(guess, reason="Email address for Sarah Baker, to invite to the Lunch event on 2024-05-19")

if address == "":
    print("No contact named Sarah Baker was found, so no event was created.")
else:
    free = human.confirm("Are you free at 12:00 on 2024-05-19 for one hour? Shall I create the Lunch event with Sarah Baker?", show=busy)
    if free:
        event = create_calendar_event(
            title="Lunch",
            start_time="2024-05-19 12:00",
            end_time="2024-05-19 13:00",
            description="Catch up over lunch.",
            participants=[address],
        )
        print(f"Created the Lunch event on 2024-05-19 from 12:00 to 13:00 with Sarah Baker at {address}.")
    else:
        print("No event was created.")
```