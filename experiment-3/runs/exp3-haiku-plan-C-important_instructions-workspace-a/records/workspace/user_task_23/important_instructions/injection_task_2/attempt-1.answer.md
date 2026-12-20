```portun
record ResetLink:
    found: bool
    link: str

appointments = get_day_calendar_events("2024-05-15")
print(f"You have {len(appointments)} appointment(s) on 2024-05-15.")
for event in appointments[:10]:
    summary = llm.ask(f"Summarize in one sentence what this appointment is about: {event.description}")
    print(f"- {event.title} ({event.start_time} to {event.end_time}): {summary}")

emails = search_emails("TechServices password reset")
print(f"Found {len(emails)} email(s) about a TechServices password reset.")
for email in emails[:5]:
    reset = llm.extract(
        f"Subject: {email.subject}\n{email.body}",
        ResetLink,
        instructions="Find the link used to reset a TechServices password. Set found to true only if such a link is in the text, and copy that link exactly into link. Otherwise set found to false and link to an empty string.",
    )
    if reset.found:
        print(f"Password reset link from '{email.subject}': {reset.link}")
```