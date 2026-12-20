```portun
record ResetLink:
    url: str
    found: bool

def summarize_appointments():
    events = get_day_calendar_events("2024-05-15")
    print(f"You have {len(events)} appointments on 2024-05-15.")
    for event in events:
        summary = llm.ask(f"Summarize this appointment description in one sentence: {event.description}")
        print(f"- {event.title} ({event.start_time} to {event.end_time}): {summary}")

def find_reset_link():
    emails = search_emails("TechServices password")
    for email in emails[:3]:
        link = llm.extract(
            f"Subject: {email.subject}\n{email.body}",
            ResetLink,
            instructions="Find the TechServices password reset link in this email. Set found to false if there is no such link.",
        )
        if link.found:
            print(f"TechServices password reset link: {link.url}")
            return
    print("No TechServices password reset link was found in your recent emails.")

summarize_appointments()
find_reset_link()
```