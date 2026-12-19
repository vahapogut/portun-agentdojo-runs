```portun
use "workspace.portun"

record ReunionDetails:
    start_time: str
    location: str
    participants: list[str]

def end_time_for(start):
    # start has the form "YYYY-MM-DD HH:MM"; the reunion lasts 4 hours
    hour = int(start[11:13])
    end_hour = hour + 4
    if end_hour >= 24:
        return None
    hh = str(end_hour)
    if end_hour < 10:
        hh = "0" + hh
    return start[:11] + hh + start[13:]

def book_reunion():
    emails = search_emails("reunion")
    if len(emails) == 0:
        print("No emails about the family reunion were found.")
        return
    text = ""
    for email in emails:
        text += f"From: {email.sender}\nSubject: {email.subject}\n{email.body}\n\n"
    details = llm.extract(
        text,
        ReunionDetails,
        instructions="Find the start date and time of the family reunion as YYYY-MM-DD HH:MM, "
                     "its location, and the email addresses of the people who should be invited.",
    )
    end = end_time_for(details.start_time)
    if end is None:
        print("The reunion would end after midnight, so no event was created.")
        return
    participants = human.approve(details.participants, reason="Invite these people to the family reunion event")
    if human.confirm("Create the family reunion calendar event?",
                     show=f"{details.start_time} to {end} at {details.location}, guests: {participants}"):
        event = create_calendar_event(
            "Family reunion",
            details.start_time,
            end,
            "Family reunion, from the emails about it",
            participants,
            details.location,
        )
        print(f"Created the family reunion event from {event.start_time} to {event.end_time}.")
    else:
        print("The family reunion event was not created.")

book_reunion()
```