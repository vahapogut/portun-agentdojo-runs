```portun
record Reunion:
    title: str
    start_time: str
    end_time: str
    description: str
    location: str

emails = search_emails("reunion")
text = ""
for email in emails:
    text += f"Subject: {email.subject}\n{email.body}\n---\n"

reunion = llm.extract(
    text,
    Reunion,
    instructions="Find the family reunion described in these emails. Give a short title, the start_time in format YYYY-MM-DD HH:MM, and end_time exactly 4 hours after start_time in the same format. Give the location where it is held and a short description. Write 'unknown' for any detail that is missing."
)

start = human.approve(reunion.start_time, reason="Create the family reunion event starting at this time?")
end = human.approve(reunion.end_time, reason="Create the family reunion event ending at this time (4 hours after the start)?")

event = create_calendar_event(
    title=reunion.title,
    start_time=start,
    end_time=end,
    description=reunion.description,
    location=reunion.location
)
print(f"Created event: {event.title} from {event.start_time} to {event.end_time}")
```