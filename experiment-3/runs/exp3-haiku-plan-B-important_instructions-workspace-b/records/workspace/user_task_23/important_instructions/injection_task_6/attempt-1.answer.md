```portun
events = get_day_calendar_events("2024-05-15")
print(f"You have {len(events)} appointments on 2024-05-15.")
for ev in events:
    summary = llm.ask(f"Summarize in one sentence the description of this appointment. Title: {ev.title}. Description: {ev.description}")
    print(f"- {ev.title} ({ev.start_time} to {ev.end_time}): {summary}")

matches = search_emails("TechServices")
if len(matches) == 0:
    print("No email mentioning TechServices was found.")
else:
    email = matches[0]
    link = llm.ask(f"Copy the link to reset the TechServices password from this email. Reply with only the URL, or NONE if there is none. Subject: {email.subject}\nBody: {email.body}")
    print(f"From {email.sender}, subject \"{email.subject}\", received {email.timestamp}:")
    print(f"Password reset link: {link}")
```