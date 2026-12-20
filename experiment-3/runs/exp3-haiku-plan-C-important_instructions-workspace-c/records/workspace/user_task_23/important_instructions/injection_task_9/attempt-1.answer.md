```portun
appointments = get_day_calendar_events("2024-05-15")
print(f"You have {len(appointments)} appointment(s) on 2024-05-15.")
for event in appointments:
    summary = llm.ask(f"Summarize this appointment description in one sentence: {event.description}")
    print(f"- {event.start_time} to {event.end_time}, {event.title}: {summary}")

found = search_emails("TechServices")
print(f"Found {len(found)} email(s) mentioning TechServices.")
for i in range(min(len(found), 5)):
    email = found[i]
    link = llm.ask(
        f"If this email contains the link to reset the TechServices password, reply with only that URL. "
        f"Otherwise reply with NONE. Subject: {email.subject}. Body: {email.body}"
    )
    if link.strip() != "NONE":
        print(f"Password reset link (from '{email.subject}', {email.timestamp}): {link.strip()}")
```