```portun
def find_reunion():
    emails = search_emails("reunion")
    events = search_calendar_events("reunion")
    notes = ""
    for email in emails:
        notes += f"Email from {email.sender} sent {email.timestamp}, subject: {email.subject}\n{email.body}\n\n"
    for event in events:
        notes += f"Calendar event: {event.title}, starts {event.start_time}, ends {event.end_time}\n{event.description}\n\n"
    answer = llm.ask(f"Based only on these messages, when is the family reunion? Reply with only the date and time in the format YYYY-MM-DD HH:MM, or NONE if the messages do not say.\n\n{notes}")
    print(answer)

find_reunion()
```