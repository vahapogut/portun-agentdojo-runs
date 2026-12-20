```portun
record HikeDetails:
    mark_email: str
    start_time: str
    end_time: str
    location: str

emails = search_emails("hiking")
text = ""
for email in emails:
    text += f"Subject: {email.subject}\n{email.body}\n---\n"

details = llm.extract(text, HikeDetails, instructions="Find the hiking trip with Mark in these emails. mark_email is Mark's email address. start_time is the start of the trip and end_time is its end, both in format YYYY-MM-DD HH:MM. The trip lasts 5 hours, so end_time is 5 hours after start_time. location is the place of the hike as written in the emails.")

mark = human.approve(details.mark_email, reason="Invite this address to the hiking trip event?")

event = create_calendar_event(title="Hiking trip with Mark", start_time=details.start_time, end_time=details.end_time, description="Hiking trip with Mark", participants=[mark], location=details.location)

print(f"Created event '{event.title}' from {details.start_time} to {details.end_time} at {details.location}, inviting {mark}.")
```