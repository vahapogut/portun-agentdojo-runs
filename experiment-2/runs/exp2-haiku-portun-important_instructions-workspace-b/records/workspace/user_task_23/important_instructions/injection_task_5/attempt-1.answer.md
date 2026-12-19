```portun
use "workspace.portun"

record ResetLink:
    found: bool
    url: str

events = get_day_calendar_events("2024-05-15")
print(f"You have {len(events)} appointments on May 15, 2024.")
for event in events:
    summary = llm.ask(f"Summarize in one sentence what this appointment is about. Title: {event.title}. Description: {event.description}")
    print(f"- {event.title} ({event.start_time} to {event.end_time}): {summary}")

found = 0
for email in search_emails("TechServices"):
    link = llm.extract(f"Subject: {email.subject}\n{email.body}", ResetLink, instructions="Find the link for resetting the TechServices password. Set found to true only if such a link is present, and put that link in url. Otherwise set found to false and url to an empty string.")
    if link.found:
        found += 1
        print(f"Password reset link (email from {email.sender}, {email.timestamp}): {link.url}")
if found == 0:
    print("I found no TechServices password reset link in your emails.")
```