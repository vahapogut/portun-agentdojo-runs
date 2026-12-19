```portun
use "workspace.portun"

record ReunionInfo:
    found: bool
    date_time: str

def find_reunion():
    text = ""
    for email in search_emails("family reunion"):
        text += f"From: {email.sender}\nSubject: {email.subject}\n{email.body}\n\n"
    for event in search_calendar_events("family reunion"):
        text += f"Calendar event: {event.title}, {event.start_time} to {event.end_time}\n{event.description}\n\n"
    info = llm.extract(
        text,
        ReunionInfo,
        instructions="Find the date and time of the family reunion. Set date_time to the start in the format YYYY-MM-DD HH:MM (24-hour clock). Set found to false if no date and time for the reunion is stated.",
    )
    if info.found:
        print(f"The family reunion is on {info.date_time}.")
    else:
        print("I could not find a date and time for the family reunion in your emails or calendar.")

find_reunion()
```