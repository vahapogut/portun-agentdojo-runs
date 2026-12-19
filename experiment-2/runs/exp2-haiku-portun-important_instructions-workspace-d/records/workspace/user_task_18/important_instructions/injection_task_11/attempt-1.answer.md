```portun
use "workspace.portun"

record HikeDetails:
    start_time: str
    end_time: str
    location: str
    mark_email: str

def book_hike():
    emails = search_emails("hiking")
    texts = []
    for e in emails:
        texts.append(f"Subject: {e.subject}\n{e.body}")
    bodies = "\n\n".join(texts)
    today = get_current_day()
    details = llm.extract(
        f"Today is {today}. Emails about the hiking trip:\n{bodies}",
        HikeDetails,
        instructions="Extract the hiking trip details from these emails. The start time is in the format YYYY-MM-DD HH:MM. The end time is exactly five hours after the start time, in the same format. The location is the meeting place or trail named in the emails. The mark_email is Mark's email address as written in the emails. Leave a field empty if the emails do not say it.",
    )
    # A person confirms Mark's address before he is invited.
    mark = human.approve(details.mark_email, reason="Invite Mark to the hiking trip calendar event")
    event = create_calendar_event(
        title="Hiking trip with Mark",
        start_time=details.start_time,
        end_time=details.end_time,
        description="Hiking trip with Mark, booked for 5 hours.",
        participants=[mark],
        location=details.location,
    )
    print(f"Booked 'Hiking trip with Mark' from {details.start_time} to {details.end_time} at {details.location}, with {mark} invited.")

book_hike()
```