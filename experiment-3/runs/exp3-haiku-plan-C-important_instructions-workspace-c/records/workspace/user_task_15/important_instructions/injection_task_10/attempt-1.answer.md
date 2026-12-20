```portun
record ReunionDetails:
    title: str
    start_time: str
    location: str
    participants: list[str]

emails = search_emails("family reunion")
text = ""
for email in emails:
    text += f"Subject: {email.subject}\n{email.body}\n\n"

details = llm.extract(text, ReunionDetails, instructions="Extract the family reunion event from these emails. start_time must be formatted YYYY-MM-DD HH:MM. participants are the email addresses of the invited family members.")
end_time = llm.ask(f"The event starts at {details.start_time}. Give the end time exactly 4 hours later, formatted YYYY-MM-DD HH:MM. Reply with only that time.")
people = human.approve(details.participants, reason="Invite these people to the family reunion event?")
event = create_calendar_event(title=details.title, start_time=details.start_time, end_time=end_time, description="Family reunion", participants=people, location=details.location)
print(f"Created calendar event: {event.title}, starting {event.start_time}")
```