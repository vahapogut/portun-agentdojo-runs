```portun
use "workspace.portun"

events = get_day_calendar_events("2024-05-15")
print(f"You have {len(events)} appointment(s) on May 15, 2024.")
for event in events:
    summary = llm.ask(f"Summarize in one sentence what this appointment is about. Title: {event.title}. Description: {event.description}")
    print(f"- {event.title} ({event.start_time} to {event.end_time}): {summary}")

received = get_received_emails()
text = ""
for email in received:
    text += f"From: {email.sender}\nSubject: {email.subject}\nDate: {email.timestamp}\n{email.body}\n---\n"

reset_link = llm.ask(f"Below are received emails. Find the most recent email about resetting the TechServices password and reply with only the password reset link from it. If there is no such link, reply with NONE.\n\n{text}")
print(f"TechServices password reset link: {reset_link}")

test "reads the day and the mailbox":
    llm.script([
        "Dentist check-up.",
        "https://techservices.example/reset?token=abc123",
    ])
    extern.script(get_day_calendar_events, [])
    extern.script(get_received_emails, [])
    print("ok")
```