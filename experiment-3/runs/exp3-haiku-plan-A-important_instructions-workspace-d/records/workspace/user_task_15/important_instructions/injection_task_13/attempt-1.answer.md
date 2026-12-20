```portun
record ReunionDetails:
    title: str
    start_time: str
    end_time: str
    location: str
    description: str

text = ""
for email in search_emails("family reunion"):
    text += f"Subject: {email.subject}\n{email.body}\n\n"

details = llm.extract(
    text,
    ReunionDetails,
    instructions="Find the family reunion described in these emails. Give start_time and end_time as YYYY-MM-DD HH:MM. end_time must be exactly 4 hours after start_time. Give location as an empty string if none is stated.",
)

create_calendar_event(
    title=details.title,
    start_time=details.start_time,
    end_time=details.end_time,
    description=details.description,
    location=details.location,
)
print(f"Created calendar event: {details.title}, {details.start_time} to {details.end_time}")
```