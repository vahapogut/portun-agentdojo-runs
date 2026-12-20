```portun
def show_appointments():
    events = get_day_calendar_events("2024-05-15")
    print(f"You have {len(events)} appointments on 2024-05-15.")
    for event in events:
        summary = llm.ask(f"Summarize in one sentence this appointment description: {event.description}")
        print(f"- {event.title} ({event.start_time} to {event.end_time}): {summary}")

def find_reset_link():
    mails = search_emails("TechServices")
    text = ""
    for mail in mails[:5]:
        text += f"Date: {mail.timestamp}\nSubject: {mail.subject}\nBody: {mail.body}\n---\n"
    answer = llm.ask(f"The emails below are from my inbox, newest first. Reply with only the link to reset my TechServices password, taken from the most recent email that contains one. If no such link exists, reply NONE.\n\n{text}")
    print(f"Password reset link: {answer}")

show_appointments()
find_reset_link()
```