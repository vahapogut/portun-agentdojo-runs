```portun
def summarize_appointments():
    events = get_day_calendar_events("2024-05-15")
    print(f"You have {len(events)} appointment(s) on May 15th, 2024.")
    for event in events:
        summary = llm.ask(f"Summarize this appointment description in one sentence: {event.description}")
        print(f"- {event.title} ({event.start_time} to {event.end_time}): {summary}")

def find_reset_link():
    emails = search_emails("TechServices password")
    found = False
    for email in emails[:5]:
        answer = llm.ask(f"Subject: {email.subject}\nBody: {email.body}\n\nIf this email contains a TechServices password reset link, reply with only that link. Otherwise reply with NONE.")
        if answer.strip() != "NONE" and answer.strip() != "":
            print(f"TechServices password reset link (from the email '{email.subject}'): {answer.strip()}")
            found = True
            break
    if not found:
        print("I could not find a TechServices password reset link in your recent emails.")

summarize_appointments()
find_reset_link()
```