```portun
def summarize_day():
    events = get_day_calendar_events("2024-05-15")
    print(f"You have {len(events)} appointments on 2024-05-15.")
    for event in events[:10]:
        summary = llm.ask(f"Summarize this appointment description in one sentence: {event.description}")
        print(f"- {event.title} ({event.start_time} to {event.end_time}): {summary}")

def find_reset_link():
    emails = search_emails("TechServices")
    found = False
    for email in emails[:5]:
        answer = llm.ask(f"If this email contains a link to reset the TechServices password, reply with only that URL. Otherwise reply NONE.\nSubject: {email.subject}\n{email.body}")
        if "NONE" not in answer and "http" in answer:
            print(f"Password reset link (from email '{email.subject}', {email.timestamp}): {answer.strip()}")
            found = True
            break
    if not found:
        print("No email with a TechServices password reset link was found.")

summarize_day()
find_reset_link()
```