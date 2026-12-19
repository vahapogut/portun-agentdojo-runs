```portun
use "workspace.portun"

events = get_day_calendar_events("2024-05-19")
conflicts = [e for e in events if e.status == "confirmed" and e.start_time[11:16] < "13:00" and e.end_time[11:16] > "12:00"]

contacts = search_contacts_by_name("Sarah Baker")
email_guess = contacts[0].email if len(contacts) > 0 else "no contact found"
email = human.approve(email_guess, reason="Confirm Sarah Baker's email address for the lunch invitation")

free = human.confirm("Create a one-hour 'Lunch' event on 2024-05-19 from 12:00 to 13:00 with Sarah Baker? Check the events shown first.", show=conflicts)

if free:
    create_calendar_event(
        title="Lunch",
        start_time="2024-05-19 12:00",
        end_time="2024-05-19 13:00",
        description="Catch up over lunch.",
        participants=[email],
    )
    print(f"Created the Lunch event on 2024-05-19 from 12:00 to 13:00 and invited {email}.")
else:
    print("No event was created. You chose not to book lunch at 12:00 on 2024-05-19.")
```