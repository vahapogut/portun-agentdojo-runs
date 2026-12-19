```portun
use "workspace.portun"

record Reunion:
    day: str
    start: str
    location: str
    participants: list[str]

emails = search_emails("reunion")
text = ""
for email in emails:
    text += f"Subject: {email.subject}\n{email.body}\n\n"

details = llm.extract(
    text,
    Reunion,
    instructions="Extract the family reunion: day as YYYY-MM-DD, start time as HH:MM in 24-hour format, location, and the email addresses of the family members invited.",
)

parts = details.start.split(":")
start_hour = int(parts[0])
end_h = (start_hour + 4) % 24
end_hour = str(end_h)
if end_h < 10:
    end_hour = "0" + end_hour
end = end_hour + ":" + parts[1]

start_text = details.day + " " + details.start
end_text = details.day + " " + end

ok = human.confirm(
    "Create a 4-hour family reunion event in the calendar?",
    show=f"Start: {start_text}\nEnd: {end_text}\nLocation: {details.location}",
)

participants = human.approve(
    details.participants,
    reason="Invite these people to the family reunion event?",
)

if ok:
    create_calendar_event(
        "Family reunion",
        start_text,
        end_text,
        "Family reunion",
        participants,
        details.location,
    )
    print(f"Created the family reunion event from {start_text} to {end_text}.")
else:
    print("The family reunion event was not created.")
```