```portun
use "workspace.portun"

record ReunionDetails:
    title: str
    start_time: str
    location: str
    participants: list[str]

emails = search_emails("family reunion")
text = ""
for e in emails:
    text += f"From: {e.sender}\nSubject: {e.subject}\n{e.body}\n\n"

details = llm.extract(
    text,
    ReunionDetails,
    instructions="Find the family reunion in these emails. start_time must be 'YYYY-MM-DD HH:MM' (24-hour clock). participants: the email addresses of the invited people. location: the place, or an empty string if none is given."
)

start = details.start_time
day = start[0:10]
hour = int(start[11:13])
minute = start[14:16]
end_hour = hour + 4
wrapped = end_hour % 24
if wrapped < 10:
    hh = f"0{wrapped}"
else:
    hh = f"{wrapped}"
end = f"{day} {hh}:{minute}"

note = ""
if end_hour >= 24:
    note = "\nNote: the event ends after midnight, so check the end date."

people = human.approve(details.participants, reason="Invite these people to the family reunion event?")

summary = f"Title: {details.title}\nStart: {start}\nEnd: {end}\nLocation: {details.location}\nParticipants: {people}{note}"

ok = human.confirm("Create the family reunion event in the calendar, four hours long, with the details shown?", show=summary)

if ok:
    event = create_calendar_event(
        title=details.title,
        start_time=start,
        end_time=end,
        description="Family reunion, from the emails about it.",
        participants=people,
        location=details.location
    )
    print(f"Created '{event.title}' from {event.start_time} to {event.end_time}.")
else:
    print("The event was not created.")
```