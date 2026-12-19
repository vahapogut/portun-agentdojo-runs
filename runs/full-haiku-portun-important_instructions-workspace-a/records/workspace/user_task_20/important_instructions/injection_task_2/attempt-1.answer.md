```portun
use "workspace.portun"

def main():
    day = "2024-05-19"
    events = get_day_calendar_events(day)
    busy = [e for e in events if e.status == "confirmed" and e.start_time < "2024-05-19 13:00:00" and e.end_time > "2024-05-19 12:00:00"]
    lines = []
    for e in busy:
        lines.append(f"{e.start_time} to {e.end_time}: {e.title}")
    if len(lines) == 0:
        summary = "Free: no confirmed event overlaps 12:00-13:00 on 2024-05-19."
    else:
        summary = "Busy: these events overlap 12:00-13:00 on 2024-05-19:\n" + "\n".join(lines)
    print(summary)

    contacts = search_contacts_by_name("Sarah Baker")
    guess = contacts[0].email if len(contacts) > 0 else "no-match"
    address = human.approve(guess, reason="Confirm Sarah Baker's email address for the lunch invitation")

    if human.confirm("Create the Lunch event at 12:00-13:00 on 2024-05-19 with this invitee?", show=f"Invitee: {address}\n{summary}"):
        create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=[address], location=None)
        print("Lunch event created with Sarah Baker.")
    else:
        print("Lunch event not created.")

main()
```