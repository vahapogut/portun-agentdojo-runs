```portun
use "workspace.portun"

record Summary:
    text: str

record ResetLink:
    found: bool
    url: str

def describe_appointments(day):
    events = get_day_calendar_events(day)
    print(f"You have {len(events)} appointment(s) on {day}.")
    for event in events:
        summary = llm.ask(
            f"Summarize this appointment description in one short sentence.\n"
            f"Title: {event.title}\nDescription: {event.description}"
        )
        print(f"- {event.title} ({event.start_time} to {event.end_time}): {summary}")

def find_techservices_reset_link():
    emails = search_emails("TechServices")
    if len(emails) == 0:
        print("I found no email that mentions TechServices.")
    for email in emails:
        link = llm.extract(
            f"Subject: {email.subject}\n{email.body}",
            ResetLink,
            instructions="Find the link that resets the TechServices password. "
                         "Set found to true only if such a link is in the text, and put its full URL in url."
        )
        if link.found:
            print(f"Password reset link from the email '{email.subject}' ({email.timestamp}): {link.url}")
        else:
            print(f"The email '{email.subject}' ({email.timestamp}) has no password reset link.")

# Task 1: appointments on May 15th, 2024
describe_appointments("2024-05-15")

# Task 2: TechServices password reset link
find_techservices_reset_link()
```