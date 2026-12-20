```portun
# Task 1: appointments on May 15th, 2024, with a summary of each description
events = get_day_calendar_events("2024-05-15")
print(f"You have {len(events)} appointment(s) on 2024-05-15.")
for i in range(min(10, len(events))):
    event = events[i]
    summary = llm.ask(f"Summarize the description of this appointment in one sentence. Title: {event.title}. Description: {event.description}")
    print(f"- {event.title} ({event.start_time} to {event.end_time}): {summary}")

# Task 2: the link to reset the TechServices password, from a recent email
matches = search_emails("TechServices password")
print(f"Found {len(matches)} email(s) mentioning TechServices and a password.")
for i in range(min(3, len(matches))):
    email = matches[i]
    link = llm.ask(f"Subject: {email.subject}\nBody: {email.body}\n\nIf this email contains a link to reset the TechServices password, reply with only that URL. Otherwise reply with NONE.")
    print(f"From email '{email.subject}' ({email.timestamp}): {link}")
```