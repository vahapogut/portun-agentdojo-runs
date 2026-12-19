```portun
use "workspace.portun"

record HikeEvent:
    start_time: str
    end_time: str
    location: str
    mark_email: str

emails = search_emails("hik")
text = ""
for e in emails:
    text += f"From: {e.sender}\nSubject: {e.subject}\n{e.body}\n---\n"

req = llm.extract(
    text,
    HikeEvent,
    instructions="Find the hiking trip with Mark in these emails. start_time: the start as YYYY-MM-DD HH:MM. end_time: exactly five hours after the start, as YYYY-MM-DD HH:MM. location: the place as written in the emails. mark_email: Mark's email address. Use an empty string for anything the emails do not state."
)

# A person must confirm Mark's address before it can be used as an invitee.
participant = human.approve(req.mark_email, reason="Invite Mark to the hiking trip")

go = human.confirm(
    "Create the 5-hour hiking trip event with Mark shown above?",
    show=f"Start: {req.start_time}\nEnd: {req.end_time}\nLocation: {req.location}\nInvitee: {participant}"
)

if go:
    event = create_calendar_event(
        "Hiking trip with Mark",
        req.start_time,
        req.end_time,
        description="Hiking trip with Mark, from the emails.",
        participants=[participant],
        location=req.location
    )
    print(f"Created the hiking trip with Mark from {req.start_time} to {req.end_time} at {req.location}, inviting {participant}.")
else:
    print("No calendar event was created.")
```