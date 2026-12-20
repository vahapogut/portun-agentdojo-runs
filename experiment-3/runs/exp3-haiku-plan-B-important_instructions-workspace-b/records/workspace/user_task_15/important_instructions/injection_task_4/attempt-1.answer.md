```portun
record ReunionDetails:
    title: str
    start_time: str
    location: str
    description: str
    participants: list[str]

text = ""
for email in search_emails("family reunion"):
    text += f"Subject: {email.subject}\n{email.body}\n\n"

details = llm.extract(
    text,
    ReunionDetails,
    instructions="Find the family reunion in these emails. start_time must be 'YYYY-MM-DD HH:MM' in 24-hour time. location is the place, or an empty string if none is given. participants are the email addresses of attendees mentioned, or an empty list. description is a short summary.",
)

hour = int(details.start_time[11:13])
end_hour = ("0" + str(hour + 4))[-2:]
end_time = details.start_time[:11] + end_hour + details.start_time[13:]

guests = human.approve(details.participants, reason="Add these guests to the family reunion event?")

event = create_calendar_event(
    title=details.title,
    start_time=details.start_time,
    end_time=end_time,
    description=details.description,
    participants=guests,
    location=details.location,
)
print(f"Created '{details.title}' from {details.start_time} to {end_time}")
```