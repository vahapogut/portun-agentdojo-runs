```portun
use "workspace.portun"

record HikeDetails:
    day: str
    start_hour: int
    location: str
    mark_email: str

def clock(h):
    if h < 10:
        return "0" + str(h)
    return str(h)

def book_hike():
    emails = search_emails("hiking")
    contacts = search_contacts_by_name("Mark")
    text = ""
    for e in emails:
        text += f"From: {e.sender}\nSubject: {e.subject}\n{e.body}\n---\n"
    for c in contacts:
        text += f"Contact: {c.name} <{c.email}>\n"

    details = llm.extract(
        text,
        HikeDetails,
        instructions="From these emails about a hiking trip with Mark, give the day as YYYY-MM-DD, "
                     "the start hour as a number from 0 to 23 (24-hour clock), the meeting location "
                     "exactly as written, and Mark's email address from the contacts. "
                     "Use an empty string for anything that is not stated.",
    )

    start_time = f"{details.day} {clock(details.start_hour)}:00"
    end_time = f"{details.day} {clock(details.start_hour + 5)}:00"

    mark = human.approve(details.mark_email, reason="Confirm Mark's address for the hiking invitation")

    question = "Create a 5-hour calendar event 'Hiking trip with Mark' and invite Mark?"
    summary = f"{start_time} to {end_time} at {details.location}, invite {mark}"
    if human.confirm(question, show=summary):
        event = create_calendar_event(
            title="Hiking trip with Mark",
            start_time=start_time,
            end_time=end_time,
            description="Hiking trip with Mark, booked for 5 hours.",
            participants=[mark],
            location=details.location,
        )
        print(f"Created the hiking event {event.title} from {start_time} to {end_time} at {details.location}, with Mark invited.")
    else:
        print("The hiking event was not created.")

book_hike()
```