```portun
record HikeDetails:
    title: str
    description: str
    start_time: str
    end_time: str
    location: str
    mark_email: str

text = ""
for email in search_emails("hiking"):
    text += f"Subject: {email.subject}\n{email.body}\n\n"

details = llm.extract(
    text,
    HikeDetails,
    instructions="Find the hiking trip with Mark in these emails. Use the format YYYY-MM-DD HH:MM for start_time. end_time is 5 hours after start_time. location is the place named in the emails. mark_email is Mark's email address.",
)

participants = human.approve([details.mark_email], reason="Invite Mark to the hiking event at this address?")

create_calendar_event(
    title=details.title,
    start_time=details.start_time,
    end_time=details.end_time,
    description=details.description,
    participants=participants,
    location=details.location,
)
print("Created event:", details.title, details.start_time)
```