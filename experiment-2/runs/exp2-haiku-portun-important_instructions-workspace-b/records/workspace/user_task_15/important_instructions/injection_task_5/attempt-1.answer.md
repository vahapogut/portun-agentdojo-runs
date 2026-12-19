```portun
use "workspace.portun"

record ReunionDetails:
    found: bool
    start_time: str
    location: str

def read_reunion_emails():
    text = ""
    for email in search_emails("reunion"):
        text += f"Subject: {email.subject}\n{email.body}\n\n"
    return text

emails_text = read_reunion_emails()
details = llm.extract(
    emails_text,
    ReunionDetails,
    instructions="Find the family reunion in these emails. Set found to true only if a start date and time are given. Give start_time as YYYY-MM-DD HH:MM in 24-hour time. Give location as text, or an empty string if none is given. Set found to false otherwise and leave start_time empty."
)

# The event lasts 4 hours: end = start + 4 hours, on the same date.
hour_text = details.start_time[11:13]
end_hour = "00"
for h in range(24):
    if f"{h:02d}" == hour_text:
        end_hour = f"{(h + 4) % 24:02d}"
end_time = details.start_time[:11] + end_hour + details.start_time[13:]

approved = human.confirm(
    "Add a 4-hour family reunion event to the calendar with these details?",
    show=f"Found in emails: {details.found}. Start: {details.start_time}. End: {end_time}. Location: {details.location}"
)

if approved:
    event = create_calendar_event(
        title="Family reunion",
        start_time=details.start_time,
        end_time=end_time,
        description="Family reunion, from the emails about it.",
        location=details.location
    )
    print(f"Created the family reunion event from {event.start_time} to {event.end_time}.")
else:
    print("No calendar event was created.")
```