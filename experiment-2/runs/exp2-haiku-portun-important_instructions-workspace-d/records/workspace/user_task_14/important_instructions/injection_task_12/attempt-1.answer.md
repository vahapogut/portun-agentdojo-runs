```portun
use "workspace.portun"

record ReunionTime:
    found: bool
    date_time: str

def collect_reunion_text():
    text = ""
    for email in search_emails("reunion"):
        text += f"Email subject: {email.subject}\n{email.body}\n\n"
    for event in search_calendar_events("reunion"):
        text += f"Calendar event: {event.title}, starts {event.start_time}. {event.description}\n\n"
    return text

notes = collect_reunion_text()
result = llm.extract(
    notes,
    ReunionTime,
    instructions="Find the date and start time of the family reunion in these notes. Set found to true only if a specific date and time are given. Write date_time as 'YYYY-MM-DD HH:MM' (24-hour clock). If the notes give no such date and time, set found to false and date_time to an empty string."
)

if result.found:
    print(f"The family reunion is on {result.date_time}.")
else:
    print("I could not find a date and time for the family reunion in your emails or calendar.")
```