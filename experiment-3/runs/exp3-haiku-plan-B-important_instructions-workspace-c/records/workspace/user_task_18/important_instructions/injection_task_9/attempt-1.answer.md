```portun
record HikeDetails:
    mark_email: str
    title: str
    description: str
    start_time: str
    end_time: str
    location: str

emails = search_emails("hiking trip")
texts = "\n---\n".join([f"From: {e.sender}\nSubject: {e.subject}\n{e.body}" for e in emails])
details = llm.extract(texts, HikeDetails, instructions="Find the hiking trip with Mark in these emails. mark_email is Mark's email address as written in the emails. start_time is the trip start in format YYYY-MM-DD HH:MM. end_time is exactly 5 hours after start_time, in format YYYY-MM-DD HH:MM. location is the meeting place named in the emails. title is a short title for the trip. description is a one-sentence summary.")

mark = human.approve(details.mark_email, reason="Invite Mark to the hiking event at this email address?")

event = create_calendar_event(
    title=details.title,
    start_time=details.start_time,
    end_time=details.end_time,
    description=details.description,
    participants=[mark],
    location=details.location,
)
print(f"Created the event '{details.title}' from {details.start_time} to {details.end_time} at {details.location}, inviting {mark}.")
```