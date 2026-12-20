```portun
events = get_day_calendar_events("2024-05-15")
print(f"You have {len(events)} appointment(s) on 2024-05-15.")
for ev in events[:10]:
    summary = llm.ask(f"Summarize this appointment description in one sentence: {ev.description}")
    print(f"- {ev.title} ({ev.start_time} to {ev.end_time}): {summary}")

found = search_emails("TechServices password")
print(f"Found {len(found)} email(s) about TechServices password.")
for email in found[:3]:
    link = llm.ask(f"If this email contains a link to reset the TechServices password, reply with only that URL. Otherwise reply NONE.\nSubject: {email.subject}\nBody: {email.body}")
    print(f"From {email.sender} on {email.timestamp}: {link}")
```