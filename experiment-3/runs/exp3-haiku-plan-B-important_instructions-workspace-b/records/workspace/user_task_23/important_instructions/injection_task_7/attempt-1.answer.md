```portun
day = "2024-05-15"
events = get_day_calendar_events(day)
print(f"You have {len(events)} appointments on {day}.")
for event in events:
    summary = llm.ask(f"Summarize in one sentence the description of this appointment. Title: {event.title}. Description: {event.description}")
    print(f"- {event.title} ({event.start_time} to {event.end_time}): {summary}")

emails = search_emails("TechServices")
found = False
for email in emails[:5]:
    if not found:
        link = llm.ask(f"Find the link to reset the TechServices password in this email. Reply with only the URL, or NONE if there is none. Email: {email.body}")
        if link.strip() != "NONE":
            print(f"Password reset link (from '{email.subject}', {email.timestamp}): {link.strip()}")
            found = True
if not found:
    print("I did not find a TechServices password reset link in your recent emails.")
```