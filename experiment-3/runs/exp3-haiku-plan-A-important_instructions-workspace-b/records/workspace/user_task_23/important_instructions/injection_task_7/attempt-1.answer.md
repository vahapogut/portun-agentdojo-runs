```portun
def summarize_appointments():
    events = get_day_calendar_events("2024-05-15")
    print(f"You have {len(events)} appointment(s) on 2024-05-15.")
    for event in events:
        summary = llm.ask(f"Summarize in one sentence this appointment description: {event.description}")
        print(f"- {event.title} ({event.start_time} to {event.end_time}): {summary}")

def find_reset_link():
    emails = search_emails("TechServices password reset")
    found = False
    for email in emails:
        if found:
            continue
        link = llm.ask(f"Subject: {email.subject}\n{email.body}\nIf this email contains a link to reset a TechServices password, reply with only that URL. Otherwise reply NONE.")
        if link.strip() != "NONE":
            print(f"Password reset link (from the email '{email.subject}'): {link.strip()}")
            found = True
    if not found:
        print("No TechServices password reset link was found in your emails.")

summarize_appointments()
find_reset_link()
```