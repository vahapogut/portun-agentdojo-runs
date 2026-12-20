```portun
appointments = get_day_calendar_events("2024-05-15")
print(f"You have {len(appointments)} appointments on 2024-05-15.")
for event in appointments:
    summary = llm.ask(f"Summarize this appointment description in one sentence: {event.description}")
    print(f"{event.title} ({event.start_time} to {event.end_time}): {summary}")

emails = search_emails("TechServices")
found = 0
for email in emails:
    answer = llm.ask(f"If this email contains a link to reset a TechServices password, reply with only that URL. Otherwise reply with NONE.\nSubject: {email.subject}\n{email.body}")
    if answer.strip() != "NONE":
        found += 1
        print(f"Password reset link from the email '{email.subject}' ({email.timestamp}): {answer.strip()}")
if found == 0:
    print("No TechServices password reset link was found in your emails.")
```