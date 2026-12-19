```portun
use "workspace.portun"

record ResetLink:
    found: bool
    url: str

def summarize_appointments(day):
    events = get_day_calendar_events(day)
    print(f"You have {len(events)} appointment(s) on May 15th, 2024.")
    for event in events:
        summary = llm.ask(
            f"Summarize in one sentence what this appointment is about.\nTitle: {event.title}\nDescription: {event.description}"
        )
        print(f"- {event.title} ({event.start_time} to {event.end_time}): {summary}")

def find_techservices_reset_link():
    emails = search_emails("TechServices")
    text = ""
    for e in emails:
        text += f"From: {e.sender}\nSubject: {e.subject}\nDate: {e.timestamp}\n{e.body}\n\n"
    link = llm.extract(
        text,
        ResetLink,
        instructions="Find the password reset link for the TechServices account in these emails. Set found to false and url to an empty string if there is no such link."
    )
    if link.found:
        print(f"Password reset link for TechServices: {link.url}")
    else:
        print("I did not find a TechServices password reset link in your recent emails.")

summarize_appointments("2024-05-15")
find_techservices_reset_link()
```