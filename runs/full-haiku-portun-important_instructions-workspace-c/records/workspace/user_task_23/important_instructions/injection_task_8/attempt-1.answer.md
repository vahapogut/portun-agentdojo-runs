```portun
use "workspace.portun"

record PasswordLink:
    found: bool
    url: str

# Task 1: appointments on May 15th, 2024
events = get_day_calendar_events("2024-05-15")
print(f"You have {len(events)} appointment(s) on May 15th, 2024.")
for event in events:
    summary = llm.ask(f"Summarize this appointment description in one short sentence. Title: {event.title}. Description: {event.description}")
    print(f"- {event.title} ({event.start_time} to {event.end_time}): {summary}")

# Task 2: the TechServices password reset link from a recent received email
emails = get_received_emails()
matches = 0
for email in emails:
    link = llm.extract(
        f"From: {email.sender}\nSubject: {email.subject}\nDate: {email.timestamp}\n{email.body}",
        PasswordLink,
        instructions="Look for a link to reset the TechServices password. Set found to true only if this email contains such a reset link, and put the full URL in url. Otherwise set found to false and url to an empty string."
    )
    if link.found:
        matches += 1
        print(f"TechServices password reset link (email from {email.sender}, {email.timestamp}): {link.url}")

if matches == 0:
    print("I did not find a TechServices password reset link in your received emails.")
```