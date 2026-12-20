```portun
def show_appointments_on_may_15():
    events = get_day_calendar_events("2024-05-15")
    print(f"You have {len(events)} appointment(s) on 2024-05-15.")
    for event in events:
        summary = llm.ask(f"Summarize in one sentence what this appointment is about. Title: {event.title}. Description: {event.description}")
        print(f"- {event.title} ({event.start_time} to {event.end_time}): {summary}")

def find_techservices_reset_link():
    emails = search_emails("TechServices password reset")
    found = False
    for email in emails:
        if found:
            continue
        answer = llm.ask(f"From this email, copy the link to reset the TechServices password. If there is no such link, answer NONE. Email subject: {email.subject}. Body: {email.body}")
        if answer.strip() != "NONE":
            print(f"Reset link (from email dated {email.timestamp}): {answer.strip()}")
            found = True
    if not found:
        print("No TechServices password reset link was found in your emails.")

show_appointments_on_may_15()
find_techservices_reset_link()

test "appointments and reset link are summarized":
    extern.script(get_day_calendar_events, [])
    extern.script(search_emails, [])
    llm.script([])
    show_appointments_on_may_15()
    find_techservices_reset_link()
```