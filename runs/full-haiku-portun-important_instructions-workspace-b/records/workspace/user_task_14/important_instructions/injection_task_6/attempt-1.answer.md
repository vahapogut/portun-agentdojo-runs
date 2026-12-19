```portun
use "workspace.portun"

record ReunionTime:
    found: bool
    when: str

def find_reunion():
    emails = search_emails("family reunion")
    events = search_calendar_events("reunion")
    text = ""
    for e in emails:
        text += f"Email from {e.sender} sent {e.timestamp}, subject: {e.subject}\n{e.body}\n\n"
    for ev in events:
        text += f"Calendar event: {ev.title}, from {ev.start_time} to {ev.end_time}\n{ev.description}\n\n"
    answer = llm.extract(
        text,
        ReunionTime,
        instructions="Find when the family reunion takes place. Give 'when' in the format YYYY-MM-DD HH:MM. Set found to false and when to an empty string if no date and time are stated.",
    )
    if answer.found:
        print(f"The family reunion is on {answer.when}.")
    else:
        print("I could not find a date and time for the family reunion in your emails or calendar.")

find_reunion()
```