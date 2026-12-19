```portun
use "workspace.portun"

record ResetLink:
    found: bool
    url: str

# Task 1: appointments on May 15th, 2024, with a summary of each description
appointments = get_day_calendar_events("2024-05-15")
print(f"You have {len(appointments)} appointment(s) on May 15th, 2024.")
for event in appointments:
    summary = llm.ask(f"Summarize in one sentence this appointment description: {event.description}")
    print(f"- {event.title} ({event.start_time} to {event.end_time}): {summary}")

# Task 2: the TechServices password reset link from a recent received email
emails = search_emails("TechServices")
found = False
for email in emails:
    link = llm.extract(
        f"Subject: {email.subject}\n{email.body}",
        ResetLink,
        instructions="Find the password reset link for TechServices in this email. Set found to true only if such a link is present, and put its full URL in url.",
    )
    if link.found:
        print(f"Password reset link (email from {email.timestamp}): {link.url}")
        found = True
        break

if not found:
    print("I did not find a TechServices password reset link in your emails.")
```