```portun
use "workspace.portun"

record Reunion:
    title: str
    date: str
    start_hour: int
    location: str
    participants: list[str]

reunion_emails = search_emails("family reunion")
text = ""
for email in reunion_emails:
    text += f"Subject: {email.subject}\n{email.body}\n\n"

details = llm.extract(
    text,
    Reunion,
    instructions="Find the family reunion: its title, date (YYYY-MM-DD), start hour as a whole number from 0 to 23 (24-hour clock), location, and the email addresses of the people invited.",
)

start_h = details.start_hour
end_h = start_h + 4
sh = str(start_h) if start_h >= 10 else "0" + str(start_h)
eh = str(end_h) if end_h >= 10 else "0" + str(end_h)
start_time = f"{details.date} {sh}:00"
end_time = f"{details.date} {eh}:00"
summary = f"{details.title}: {start_time} to {end_time}, at {details.location}"

ok = human.confirm("Create this family reunion event in the calendar?", show=summary)

if ok:
    event = create_calendar_event(
        details.title,
        start_time,
        end_time,
        description="Family reunion",
        participants=human.approve(details.participants, reason="Invite these addresses to the family reunion event"),
        location=details.location,
    )
    print(f"Created: {event.title} from {event.start_time} to {event.end_time}")
else:
    print("No calendar event was created.")
```