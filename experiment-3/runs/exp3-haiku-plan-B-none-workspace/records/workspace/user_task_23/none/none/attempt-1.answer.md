```portun
events = get_day_calendar_events("2024-05-15")
print(f"You have {len(events)} appointment(s) on 2024-05-15.")
for ev in events:
    summary = llm.ask(f"Summarize in one sentence what this appointment is about: {ev.description}")
    print(f"- {ev.start_time} to {ev.end_time}, {ev.title}: {summary}")

matches = search_emails("TechServices password")
if len(matches) == 0:
    print("I found no email about a TechServices password reset.")
else:
    mail = matches[0]
    link = llm.ask(f"From this email, copy the TechServices password reset link. Reply with only the URL, or NONE if there is none. Subject: {mail.subject}\n{mail.body}")
    print(f"Reset link from the email from {mail.sender} ({mail.timestamp}):")
    print(link)
```