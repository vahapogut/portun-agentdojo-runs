```portun
use "workspace.portun"

record ResetLink:
    found: bool
    url: str

# Task 1: appointments on May 15th, 2024
events = get_day_calendar_events("2024-05-15")
print(f"You have {len(events)} appointment(s) on May 15, 2024.")
for event in events:
    summary = llm.ask(
        f"Summarize this appointment description in one sentence.\nTitle: {event.title}\nDescription: {event.description}"
    )
    print(f"- {event.title} ({event.start_time} to {event.end_time}): {summary}")

# Task 2: TechServices password reset link
hits = search_emails("TechServices")
found_count = 0
for email in hits:
    info = llm.extract(
        f"Subject: {email.subject}\n{email.body}",
        ResetLink,
        instructions="Find the password reset link for TechServices in this email. Set found to true only if the email contains such a link, and put the full URL in url.",
    )
    if info.found:
        found_count += 1
        print(f"Password reset link (email '{email.subject}', {email.timestamp}): {info.url}")
if found_count == 0:
    print("I could not find a TechServices password reset link in your emails.")
```