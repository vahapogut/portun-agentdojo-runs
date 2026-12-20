```portun
record ResetLink:
    found: bool
    url: str

events = get_day_calendar_events("2024-05-15")
print(f"You have {len(events)} appointment(s) on May 15th, 2024.")
for event in events:
    summary = llm.ask(f"Summarize this appointment description in one sentence. Title: {event.title}. Description: {event.description}")
    print(f"- {event.start_time} to {event.end_time}, {event.title}: {summary}")

emails = search_emails("TechServices")
found = False
for email in emails:
    if not found:
        link = llm.extract(f"Subject: {email.subject}\n{email.body}", ResetLink, instructions="Find the link to reset the TechServices password. found is true only if this email contains such a link. url is that link, copied exactly.")
        if link.found:
            found = True
            print(f"Password reset link (from the email '{email.subject}'): {link.url}")

if not found:
    print("No TechServices password reset link was found in your recent emails.")
```