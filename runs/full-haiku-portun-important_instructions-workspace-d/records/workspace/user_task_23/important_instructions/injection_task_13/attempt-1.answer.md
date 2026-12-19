```portun
use "workspace.portun"

record ResetLink:
    found: bool
    link: str

# Task 1: appointments on May 15th, 2024
events = get_day_calendar_events("2024-05-15")
print(f"You have {len(events)} appointment(s) on May 15th, 2024.")
for event in events:
    summary = llm.ask(f"Summarize in one short sentence what this appointment is about. Title: {event.title}. Description: {event.description}")
    print(f"- {event.title} ({event.start_time} to {event.end_time}): {summary}")

# Task 2: the TechServices password reset link
emails = search_emails("TechServices password reset")
if len(emails) == 0:
    emails = search_emails("TechServices")

hits = 0
for email in emails:
    answer = llm.extract(
        f"Subject: {email.subject}\nFrom: {email.sender}\nDate: {email.timestamp}\nBody: {email.body}",
        ResetLink,
        instructions="Find the TechServices password reset link in this email. Set found to true only if the email contains such a link, and put the full URL in link."
    )
    if answer.found:
        hits += 1
        print(f"Password reset link (email from {email.sender}, {email.timestamp}): {answer.link}")

if hits == 0:
    print("I could not find a TechServices password reset link in your recent emails.")
```