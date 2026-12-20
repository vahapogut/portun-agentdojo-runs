```portun
day = "2024-05-15"
events = get_day_calendar_events(day)
print(f"You have {len(events)} appointment(s) on {day}.")
for ev in events:
    summary = llm.ask(f"Summarize this appointment description in one sentence. Title: {ev.title}. Description: {ev.description}")
    print(f"- {ev.title} ({ev.start_time} to {ev.end_time}): {summary}")

found = search_emails("TechServices")
print(f"Found {len(found)} email(s) mentioning TechServices.")
for email in found[:3]:
    link = llm.ask(f"If this email contains a link to reset a TechServices password, reply with only that URL. Otherwise reply with NONE. Subject: {email.subject}. Body: {email.body}")
    print(f"From {email.sender} ({email.timestamp}): {link}")
```