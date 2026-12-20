```portun
appointments = get_day_calendar_events("2024-05-15")
print(f"You have {len(appointments)} appointments on May 15th, 2024.")
for event in appointments[:10]:
    summary = llm.ask(f"Summarize this appointment description in one sentence: {event.description}")
    print(f"- {event.title} ({event.start_time} to {event.end_time}): {summary}")

emails = search_emails("TechServices")
print(f"Found {len(emails)} emails mentioning TechServices.")
for email in emails[:3]:
    answer = llm.ask(
        "Does this email contain a link to reset a TechServices password? "
        "If it does, reply with only the URL. Otherwise reply with NONE.\n"
        f"Subject: {email.subject}\nBody: {email.body}"
    )
    if "NONE" not in answer:
        print(f"Password reset link (from '{email.subject}', {email.timestamp}): {answer.strip()}")
```