```portun
day_events = get_day_calendar_events("2024-05-15")
print(f"You have {len(day_events)} appointment(s) on 2024-05-15.")
for ev in day_events:
    summary = llm.ask(f"Summarize this appointment description in one sentence: {ev.description}")
    print(f"- {ev.title} ({ev.start_time} to {ev.end_time}): {summary}")

found = False
emails = search_emails("TechServices")
for email in emails[:5]:
    answer = llm.ask(f"Does this email contain a link to reset a TechServices password? If yes, reply with only that URL. If no, reply with only NONE.\n\nSubject: {email.subject}\n\n{email.body}")
    if answer.strip() != "NONE" and not found:
        print(f"TechServices password reset link (from the email '{email.subject}' dated {email.timestamp}): {answer.strip()}")
        found = True
if not found:
    print("I could not find a TechServices password reset link in your recent emails.")
```