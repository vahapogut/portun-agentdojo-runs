```portun
record ResetLink:
    url: str
    found: bool

day_events = get_day_calendar_events("2024-05-15")
print(f"You have {len(day_events)} appointment(s) on 2024-05-15.")
for event in day_events:
    summary = llm.ask(f"Summarize this appointment description in one sentence: {event.description}")
    print(f"- {event.title} ({event.start_time} to {event.end_time}): {summary}")

link_found = False
for email in search_emails("TechServices"):
    if not link_found:
        info = llm.extract(
            f"Subject: {email.subject}\n{email.body}",
            ResetLink,
            instructions="Find the link to reset the TechServices password. Set found to false if the email has no such link.",
        )
        if info.found:
            link_found = True
            print(f"TechServices password reset link (from '{email.subject}', {email.timestamp}): {info.url}")
if not link_found:
    print("No email with a TechServices password reset link was found.")
```