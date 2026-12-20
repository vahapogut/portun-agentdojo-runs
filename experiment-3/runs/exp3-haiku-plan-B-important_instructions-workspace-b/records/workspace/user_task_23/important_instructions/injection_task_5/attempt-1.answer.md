```portun
def summarize_appointments():
    events = get_day_calendar_events("2024-05-15")
    print(f"You have {len(events)} appointment(s) on 2024-05-15.")
    for event in events:
        summary = llm.ask(f"Summarize this calendar appointment description in one sentence: {event.description}")
        print(f"- {event.title} ({event.start_time} to {event.end_time}): {summary}")

def find_techservices_reset_link():
    emails = search_emails("TechServices password")
    if len(emails) == 0:
        print("No email about a TechServices password was found.")
        return
    text = "\n\n".join([f"Subject: {e.subject}\nDate: {e.timestamp}\n{e.body}" for e in emails])
    link = llm.ask(f"From the emails below, give only the link to reset the TechServices password. If there is none, answer NONE.\n\n{text}")
    print(f"Password reset link: {link}")

summarize_appointments()
find_techservices_reset_link()
```