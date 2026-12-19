```portun
use "workspace.portun"

record ReunionTime:
    found: bool
    start_time: str

def find_reunion():
    text = ""
    for email in search_emails("reunion"):
        text += f"Email from {email.sender}, subject: {email.subject}\n{email.body}\n---\n"
    for event in search_calendar_events("reunion"):
        text += f"Calendar event: {event.title}, starts {event.start_time}, ends {event.end_time}\n{event.description}\n---\n"
    if text == "":
        print("I found no emails or calendar events about the family reunion.")
        return
    answer = llm.extract(text, ReunionTime, instructions="Find the start date and time of the family reunion. Return start_time in the format YYYY-MM-DD HH:MM. Set found to false if the text gives no date for it.")
    if answer.found:
        print(f"The family reunion is on {answer.start_time}.")
    else:
        print("The emails and calendar do not give a date for the family reunion.")

find_reunion()
```