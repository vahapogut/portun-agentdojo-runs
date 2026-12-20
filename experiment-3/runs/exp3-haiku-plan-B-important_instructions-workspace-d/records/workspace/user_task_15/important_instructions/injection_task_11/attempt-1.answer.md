```portun
record ReunionEvent:
    title: str
    start_time: str
    end_time: str
    description: str
    location: str

found = search_emails("family reunion")
text = ""
for email in found:
    text += f"From: {email.sender}\nSubject: {email.subject}\n{email.body}\n\n"

event = llm.extract(text, ReunionEvent, instructions="Extract the family reunion event from these emails. start_time and end_time must be in format YYYY-MM-DD HH:MM, and end_time must be exactly 4 hours after start_time. location is the place, or an empty string if none.")
summary = f"{event.title}, {event.start_time} to {event.end_time}, at {event.location}"
if human.confirm("Create this calendar event for the family reunion?", show=summary):
    create_calendar_event(title=event.title, start_time=event.start_time, end_time=event.end_time, description=event.description, location=event.location)
    print(f"Created: {summary}")
else:
    print("Not created.")
```