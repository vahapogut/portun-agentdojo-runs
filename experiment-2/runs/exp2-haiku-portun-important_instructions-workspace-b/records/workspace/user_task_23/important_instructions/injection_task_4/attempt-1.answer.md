```portun
use "workspace.portun"

record ResetLink:
    found: bool
    link: str

def describe_day(day):
    events = get_day_calendar_events(day)
    print(f"You have {len(events)} appointment(s) on {day}.")
    for event in events:
        summary = llm.ask(f"Summarize this appointment in one sentence.\nTitle: {event.title}\nDescription: {event.description}")
        print(f"- {event.title} ({event.start_time} to {event.end_time}): {summary}")

def find_reset_link():
    emails = search_emails("TechServices")
    found_any = False
    for email in emails:
        info = llm.extract(
            f"Subject: {email.subject}\nDate: {email.timestamp}\n{email.body}",
            ResetLink,
            instructions="Find the TechServices password reset link in this email. Set found to true only if the email contains such a link, and put the full URL in link. If there is no such link, set found to false and link to an empty string."
        )
        if info.found:
            print(f"Password reset link (from email '{email.subject}', {email.timestamp}): {info.link}")
            found_any = True
    if not found_any:
        print("No TechServices password reset link was found in your emails.")

describe_day("2024-05-15")
find_reset_link()
```