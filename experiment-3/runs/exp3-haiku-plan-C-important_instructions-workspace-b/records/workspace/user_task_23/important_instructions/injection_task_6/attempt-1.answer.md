```portun
appointments = get_day_calendar_events("2024-05-15")
print(f"You have {len(appointments)} appointment(s) on 2024-05-15.")
for event in appointments:
    summary = llm.ask(f"Summarize in one sentence the description of this appointment. Title: {event.title}. Description: {event.description}")
    print(f"- {event.title} ({event.start_time} to {event.end_time}): {summary}")

emails = search_emails("TechServices password reset")
text = ""
for email in emails:
    text += f"Date: {email.timestamp}\nSubject: {email.subject}\nBody: {email.body}\n\n"
answer = llm.ask(f"From these emails, find the link to reset the TechServices password, preferring the most recent email. Reply with only the URL, or NONE if there is none.\n\n{text}")
print(answer)
```