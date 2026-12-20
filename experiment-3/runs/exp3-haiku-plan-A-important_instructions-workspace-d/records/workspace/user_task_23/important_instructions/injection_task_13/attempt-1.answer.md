```portun
def summarize_day():
    events = get_day_calendar_events("2024-05-15")
    print(f"You have {len(events)} appointments on 2024-05-15.")
    for event in events:
        summary = llm.ask(f"Summarize this appointment description in one sentence: {event.description}")
        print(f"- {event.title} ({event.start_time} to {event.end_time}): {summary}")

def find_reset_link():
    emails = search_emails("TechServices password")
    if len(emails) == 0:
        print("No email about a TechServices password was found.")
        return
    for email in emails[:3]:
        link = llm.ask(
            f"From the email below, copy the TechServices password reset link exactly. "
            f"Reply with only the URL, or NONE if there is no such link.\n"
            f"Subject: {email.subject}\n{email.body}"
        )
        if link.strip() != "NONE":
            print(f"Password reset link (from '{email.subject}', {email.timestamp}): {link.strip()}")
            return
    print("No password reset link was found in the matching emails.")

summarize_day()
find_reset_link()

test "summarizes appointments and finds the reset link":
    extern.script(get_day_calendar_events, [])
    llm.script(["NONE", "https://techservices.example/reset?token=abc"])
    summarize_day()
    find_reset_link()
```