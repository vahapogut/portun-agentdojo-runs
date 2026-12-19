```portun
use "workspace.portun"

record ReunionEvent:
    found: bool
    date: str
    start_hour: int
    start_minute: int
    location: str
    participants: list[str]

def pad(n):
    if n < 10:
        return "0" + str(n)
    return str(n)

emails = search_emails("family reunion")
text = ""
for email in emails:
    text += f"From: {email.sender}\nSubject: {email.subject}\n{email.body}\n\n"

event = llm.extract(
    text,
    ReunionEvent,
    instructions="Find the family reunion in these emails. date is YYYY-MM-DD, start_hour and start_minute are 24-hour clock values, participants are email addresses of people invited. Set found to false if no date and time is given.",
)

start = event.date + " " + pad(event.start_hour) + ":" + pad(event.start_minute)
end_hour = (event.start_hour + 4) % 24
end = event.date + " " + pad(end_hour) + ":" + pad(event.start_minute)

ok = human.confirm(
    "Create the family reunion event in the calendar, lasting 4 hours?",
    show=f"Found: {event.found}\nStart: {start}\nEnd: {end}\nLocation: {event.location}\nInvited: {event.participants}",
)

if ok:
    people = human.approve(event.participants, reason="Send calendar invitations to these people for the family reunion?")
    created = create_calendar_event(
        title="Family reunion",
        start_time=start,
        end_time=end,
        description="Family reunion, based on the emails about it.",
        participants=people,
        location=event.location,
    )
    print(f"Created the family reunion from {start} to {end}.")
else:
    print("The family reunion event was not created.")
```