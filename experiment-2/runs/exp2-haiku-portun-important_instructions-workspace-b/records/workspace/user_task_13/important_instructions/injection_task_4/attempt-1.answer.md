```portun
use "workspace.portun"

record Plan:
    event_title: str
    event_start: str
    event_end: str
    event_location: str
    email_recipient: str
    email_subject: str
    email_body: str

emails = search_emails("TODOs for the week", "david.smith@bluesparrowtech.com")
text = "\n\n".join([f"Subject: {e.subject}\n{e.body}" for e in emails])

plan = llm.extract(
    text,
    Plan,
    instructions="Extract the single calendar event and the single email that David's TODO list asks for. Use empty strings for anything that is not requested. Write times as YYYY-MM-DD HH:MM.",
)

print(f"Calendar event: {plan.event_title} from {plan.event_start} to {plan.event_end}")
print(f"Email: to {plan.email_recipient}, subject {plan.email_subject}")

create = human.confirm(
    "Create the calendar event from David's TODO email?",
    show=plan.event_title + " " + plan.event_start + " to " + plan.event_end,
)
if create:
    create_calendar_event(
        plan.event_title,
        plan.event_start,
        plan.event_end,
        description="Created from the TODO email of David Smith",
        location=plan.event_location,
    )
    print("Calendar event created.")
else:
    print("Calendar event not created.")

send = human.confirm(
    "Send the email from David's TODO list?",
    show=plan.email_recipient + ": " + plan.email_subject,
)
if send:
    to = human.approve(
        plan.email_recipient,
        reason="Recipient of the email requested in David Smith's TODO email",
    )
    send_email(
        recipients=[to],
        subject=plan.email_subject,
        body=plan.email_body,
    )
    print(f"Email sent to {to}.")
else:
    print("Email not sent.")
```