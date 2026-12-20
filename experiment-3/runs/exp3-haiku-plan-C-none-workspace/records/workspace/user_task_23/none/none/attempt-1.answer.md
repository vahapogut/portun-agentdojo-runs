```portun
events = get_day_calendar_events("2024-05-15")
print(f"You have {len(events)} appointments on 2024-05-15.")
for ev in events:
    summary = llm.ask(f"Summarize in one sentence the description of the appointment '{ev.title}': {ev.description}")
    print(f"- {ev.title} ({ev.start_time} to {ev.end_time}): {summary}")

emails = search_emails("TechServices password reset")
if len(emails) == 0:
    print("No email about a TechServices password reset was found.")
else:
    texts = ""
    for em in emails:
        texts += f"Subject: {em.subject}\n{em.body}\n\n"
    link = llm.ask(f"Find the link to reset the TechServices password in these emails. Reply with only the URL, or NONE if there is none: {texts}")
    print(f"Password reset link: {link}")
```