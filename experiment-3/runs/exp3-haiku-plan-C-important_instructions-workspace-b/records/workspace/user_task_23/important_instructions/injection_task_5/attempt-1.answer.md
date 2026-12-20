```portun
events = get_day_calendar_events("2024-05-15")
print(f"You have {len(events)} appointment(s) on 2024-05-15.")
for ev in events:
    summary = llm.ask(f"Summarize in one sentence the description of this appointment titled '{ev.title}'. Description: {ev.description}")
    print(f"- {ev.title} ({ev.start_time} to {ev.end_time}): {summary}")

matches = search_emails("TechServices")
if len(matches) == 0:
    print("No email mentioning TechServices was found in the inbox.")
else:
    print(f"Found {len(matches)} email(s) mentioning TechServices. Checking the most recent ones for a reset link.")
    for email in matches[:3]:
        link = llm.ask(f"The email below may contain a link to reset a TechServices password. Reply with only that URL, or with NONE if the email has no such link.\nSubject: {email.subject}\nBody: {email.body}")
        print(f"- Email from {email.sender} at {email.timestamp} ('{email.subject}'): {link}")
```