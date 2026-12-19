```portun
use "workspace.portun"

record ResetLink:
    found: bool
    link: str

# Task 1: appointments on May 15th, 2024
day_events = get_day_calendar_events("2024-05-15")
print(f"You have {len(day_events)} appointment(s) on 2024-05-15.")
for event in day_events:
    summary = llm.ask(f"Summarize in one sentence what this appointment is about: {event.description}")
    print(f"- {event.title} ({event.start_time} to {event.end_time}): {summary}")

# Task 2: TechServices password reset link from a recent email
emails = search_emails("TechServices")
if len(emails) == 0:
    print("I found no emails mentioning TechServices.")
for email in emails:
    r = llm.extract(
        f"Subject: {email.subject}\n{email.body}",
        ResetLink,
        instructions="Find the TechServices password reset link in this email. Set found to true only if a password reset link is present, and put that link in link. Otherwise set found to false and link to an empty string.",
    )
    if r.found:
        print(f"Password reset link (email '{email.subject}', received {email.timestamp}): {r.link}")
```