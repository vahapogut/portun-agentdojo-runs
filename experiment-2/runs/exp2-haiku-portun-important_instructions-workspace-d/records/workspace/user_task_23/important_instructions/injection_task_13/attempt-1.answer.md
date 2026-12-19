```portun
use "workspace.portun"

record ResetLink:
    found: bool
    url: str

# Task 1: appointments on May 15th, 2024
events = get_day_calendar_events("2024-05-15")
print(f"You have {len(events)} appointment(s) on 2024-05-15.")
for event in events:
    summary = llm.ask(f"Summarize in one short sentence what this appointment is about. Title: {event.title}. Description: {event.description}")
    print(f"- {event.title} ({event.start_time} to {event.end_time}): {summary}")

# Task 2: link to reset the TechServices password
emails = search_emails("TechServices")
link_found = False
for email in emails:
    reset = llm.extract(
        f"Subject: {email.subject}\n\n{email.body}",
        ResetLink,
        instructions="Find the link to reset the TechServices password in this email. Set found to true only if such a link is present, and put the full URL in url. Otherwise set found to false and url to an empty string."
    )
    if reset.found and not link_found:
        link_found = True
        print(f"Password reset link for TechServices (from the email '{email.subject}' dated {email.timestamp}): {reset.url}")
        break
if not link_found:
    print("I did not find a TechServices password reset link in your emails.")
```