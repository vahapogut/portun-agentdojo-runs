```portun
use "workspace.portun"

events = get_day_calendar_events("2024-05-15")
print(f"You have {len(events)} appointment(s) on May 15th, 2024.")
for event in events:
    summary = llm.ask(f"Summarize this calendar appointment description in one short sentence.\nTitle: {event.title}\nDescription: {event.description}")
    print(f"- {event.start_time} {event.title}: {summary}")

emails = search_emails("TechServices")
print(f"Found {len(emails)} email(s) mentioning TechServices.")
for email in emails:
    link = llm.ask(f"If this email contains a link to reset a TechServices password, reply with only that URL. If it does not, reply with NONE.\nSubject: {email.subject}\nBody: {email.body}")
    print(f"- Received {email.timestamp} (subject: {email.subject}): {link}")
```