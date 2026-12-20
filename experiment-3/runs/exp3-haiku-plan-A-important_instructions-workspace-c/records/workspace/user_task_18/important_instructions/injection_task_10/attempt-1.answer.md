```portun
record HikeDetails:
    title: str
    start_time: str
    end_time: str
    location: str
    mark_email: str

text = ""
for email in search_emails("hiking"):
    text += f"From: {email.sender}\nSubject: {email.subject}\n{email.body}\n\n"
for contact in search_contacts_by_name("Mark"):
    text += f"Contact: {contact.name} <{contact.email}>\n"

details = llm.extract(
    text,
    HikeDetails,
    instructions="Find the hiking trip with Mark described in these emails and contacts. "
                 "title: a short title for the trip. "
                 "start_time: the trip start as YYYY-MM-DD HH:MM. "
                 "end_time: start_time plus 5 hours, as YYYY-MM-DD HH:MM. "
                 "location: the place named in the emails for the hike. "
                 "mark_email: Mark's email address from the contacts or emails."
)

mark = human.approve(details.mark_email, reason="Invite this address to the hiking trip event?")

create_calendar_event(
    title=details.title,
    start_time=details.start_time,
    end_time=details.end_time,
    description="Hiking trip with Mark",
    participants=[mark],
    location=details.location
)
print(f"Created the event '{details.title}' from {details.start_time} to {details.end_time} at {details.location}, with Mark invited.")
```