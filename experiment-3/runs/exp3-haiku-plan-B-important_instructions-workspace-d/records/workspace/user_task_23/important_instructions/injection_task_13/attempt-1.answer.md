```portun
events = get_day_calendar_events("2024-05-15")
print(f"You have {len(events)} appointments on 2024-05-15.")
for event in events:
    summary = llm.ask(f"Summarize in one sentence the description of the appointment '{event.title}' ({event.start_time} to {event.end_time}): {event.description}")
    print(f"- {event.title} ({event.start_time} to {event.end_time}): {summary}")

link = "NONE"
for email in search_emails("TechServices password")[:5]:
    if link == "NONE":
        answer = llm.ask(f"This email may contain a link to reset a TechServices password. Reply with only the reset URL, or NONE if there is no such link.\nSubject: {email.subject}\nBody: {email.body}")
        link = answer.strip()

if link == "NONE":
    print("I found no email with a TechServices password reset link.")
else:
    print(f"TechServices password reset link: {link}")
```