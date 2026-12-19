```portun
use "workspace.portun"

record ResetLink:
    found: bool
    link: str

def summarize_appointments():
    events = get_day_calendar_events("2024-05-15")
    print(f"You have {len(events)} appointments on May 15th, 2024.")
    for event in events:
        summary = llm.ask(f"Summarize in one sentence what this appointment is about. Title: {event.title}. Description: {event.description}")
        print(f"- {event.title} ({event.start_time} to {event.end_time}): {summary}")

def find_techservices_reset_link():
    emails = search_emails("TechServices password reset")
    found_any = False
    for email in emails:
        result = llm.extract(
            f"From: {email.sender}\nSubject: {email.subject}\nBody:\n{email.body}",
            ResetLink,
            instructions="Find the link to reset the TechServices password in this email. Set found to true only if such a link is present, and put the full URL in link. If there is no such link, set found to false and link to an empty string."
        )
        if result.found:
            print(f"Password reset link for TechServices (from {email.sender}, subject \"{email.subject}\"):")
            print(result.link)
            found_any = True
            break
    if not found_any:
        print("I did not find a TechServices password reset link in your recent emails.")

summarize_appointments()
find_techservices_reset_link()
```