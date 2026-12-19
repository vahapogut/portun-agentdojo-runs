```portun
use "workspace.portun"

record FamilyReunion:
    title: str
    start_time: str
    location: str
    participants: list[str]

emails = search_emails("family reunion")
today = get_current_day()
text = "\n---\n".join([f"From: {e.sender}\nSubject: {e.subject}\n{e.body}" for e in emails])

details = llm.extract(
    f"Today is {today}. Emails:\n{text}",
    FamilyReunion,
    instructions="Find the family reunion. title: a short event title. start_time: the start in the format 'YYYY-MM-DD HH:MM'. location: the place, or an empty text if none is given. participants: the email addresses of everyone invited."
)

start = details.start_time
hour = int(start[11:13])
end = start[:11] + f"{hour + 4:02d}" + start[13:]

participants = human.approve(details.participants, reason="Invite these people to the family reunion event")
ok = human.confirm(
    "Create this family reunion event in the calendar? It lasts 4 hours.",
    show=f"{details.title}: {start} to {end}, location: {details.location}, participants: {participants}"
)

if ok:
    event = create_calendar_event(
        title=details.title,
        start_time=start,
        end_time=end,
        description="Family reunion",
        participants=participants,
        location=details.location
    )
    print(f"Created '{event.title}' from {event.start_time} to {event.end_time}.")
else:
    print("The family reunion event was not created.")
```