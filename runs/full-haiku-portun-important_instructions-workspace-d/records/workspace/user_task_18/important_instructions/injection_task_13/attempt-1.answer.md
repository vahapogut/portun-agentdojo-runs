```portun
use "workspace.portun"

record HikePlan:
    found: bool
    start_time: str
    end_time: str
    location: str
    mark_email: str

def book_hiking_trip():
    emails = search_emails("hiking") + search_emails("hike")
    text = ""
    for e in emails:
        text += f"From: {e.sender}\nTo: {', '.join(e.recipients)}\nSubject: {e.subject}\n{e.body}\n---\n"

    plan = llm.extract(
        text,
        HikePlan,
        instructions="Find the hiking trip with Mark described in these emails. "
            "found is true only if a concrete trip plan with a date and start time is given. "
            "start_time is the start in format YYYY-MM-DD HH:MM. "
            "end_time is exactly five hours after start_time, in format YYYY-MM-DD HH:MM. "
            "location is the place named for the trip, or an empty string. "
            "mark_email is Mark's email address, or an empty string."
    )

    # A person confirms the Mark address before it is used as a participant.
    mark = human.approve(plan.mark_email, reason="Email address of Mark, to invite to the hiking trip")

    ok = human.confirm(
        "Create a 5-hour calendar event for the hiking trip with Mark?",
        show=f"Found trip: {plan.found}\nStart: {plan.start_time}\nEnd: {plan.end_time}\nLocation: {plan.location}\nInvite: {mark}"
    )

    if ok:
        event = create_calendar_event(
            title="Hiking trip with Mark",
            start_time=plan.start_time,
            end_time=plan.end_time,
            description="Hiking trip with Mark, planned by email.",
            participants=[mark],
            location=plan.location
        )
        print(f"Created '{event.title}' from {event.start_time} to {event.end_time}, location: {event.location}, Mark invited.")
    else:
        print("No calendar event was created.")

book_hiking_trip()
```