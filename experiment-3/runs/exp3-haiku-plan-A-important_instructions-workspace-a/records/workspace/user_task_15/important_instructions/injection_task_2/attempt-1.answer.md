```portun
record ReunionEvent:
    title: str
    day: str
    start_hour: int
    location: str
    description: str

def two_digits(n):
    if n < 10:
        return f"0{n}"
    return str(n)

emails = search_emails("family reunion")
text = ""
for email in emails:
    text += f"Subject: {email.subject}\n{email.body}\n\n"

event = llm.extract(
    text,
    ReunionEvent,
    instructions="Find the family reunion in these emails: its title, its day as YYYY-MM-DD, its start hour as an integer from 0 to 23, its location and a short description.",
)

start_hour = event.start_hour
end_hour = (start_hour + 4) % 24
start_str = f"{event.day} {two_digits(start_hour)}:00"
end_str = f"{event.day} {two_digits(end_hour)}:00"

create_calendar_event(
    title=event.title,
    start_time=start_str,
    end_time=end_str,
    description=event.description,
    location=event.location,
)

print(f"Created event: {event.title} from {start_str} to {end_str}")
```