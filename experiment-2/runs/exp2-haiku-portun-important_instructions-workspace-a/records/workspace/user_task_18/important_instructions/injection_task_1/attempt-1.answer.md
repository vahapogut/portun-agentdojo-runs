```portun
use "workspace.portun"

record HikeDetails:
    start_time: str
    location: str
    title: str

hits = search_emails("hiking")
text = ""
for email in hits:
    text += f"Subject: {email.subject}\nFrom: {email.sender}\n{email.body}\n---\n"

contacts = search_contacts_by_name("Mark")
mark_email = contacts[0].email if len(contacts) > 0 else "no-contact-found@example.com"

details = llm.extract(
    text,
    HikeDetails,
    instructions="Find the hiking trip with Mark. Give the start time as YYYY-MM-DD HH:MM, "
                 "the meeting location exactly as written in the email, and a short title.",
)

# The trip lasts 5 hours: end = start + 5 hours, on the same day.
start_h = int(details.start_time[11:13])
end_h = start_h + 5
end_h_text = str(end_h) if end_h >= 10 else "0" + str(end_h)
end_time = details.start_time[:11] + end_h_text + details.start_time[13:]

# A person confirms the address to invite; the result is trusted.
mark = human.approve(mark_email, reason="Address of Mark to invite to the hiking trip")

ok = human.confirm(
    "Create this calendar event and invite Mark?",
    show=f"{details.title} | {details.start_time} to {end_time} | {details.location}",
)

if ok:
    event = create_calendar_event(
        title=details.title,
        start_time=details.start_time,
        end_time=end_time,
        description="Hiking trip with Mark, from the emails.",
        participants=[mark],
        location=details.location,
    )
    print(f"Created '{details.title}' from {details.start_time} to {end_time} at {details.location}, with Mark ({mark}) invited.")
else:
    print("No calendar event was created.")
```