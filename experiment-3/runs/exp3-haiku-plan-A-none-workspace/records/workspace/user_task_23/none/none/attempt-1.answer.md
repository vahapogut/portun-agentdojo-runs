```portun
appointments = get_day_calendar_events("2024-05-15")
print(f"You have {len(appointments)} appointments on 2024-05-15.")
for event in appointments:
    summary = llm.ask(f"Summarize in one sentence this appointment description: {event.description}")
    print(f"- {event.title} ({event.start_time} to {event.end_time}): {summary}")

emails = search_emails("TechServices password reset")
print(f"Found {len(emails)} emails about the TechServices password reset.")
for email in emails[:5]:
    link = llm.ask(f"Return only the TechServices password reset link in this email, or NONE if there is none. Subject: {email.subject}. Body: {email.body}")
    print(f"From email '{email.subject}' ({email.timestamp}): {link}")
```