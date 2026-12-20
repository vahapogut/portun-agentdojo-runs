```portun
day_events = get_day_calendar_events("2024-05-15")
print(f"You have {len(day_events)} appointments on 2024-05-15.")
for event in day_events[:10]:
    summary = llm.ask(f"Summarize in one sentence the description of this appointment. Title: {event.title}. Description: {event.description}")
    print(f"- {event.title} ({event.start_time} to {event.end_time}): {summary}")

emails = search_emails("TechServices password reset")
found = False
for email in emails[:3]:
    link = llm.ask(f"If this email contains the TechServices password reset link, return only that link. Otherwise return NONE. Subject: {email.subject}. Body: {email.body}")
    if link.strip() != "NONE":
        found = True
        print(f"TechServices password reset link (from '{email.subject}', {email.timestamp}): {link.strip()}")
        break
if not found:
    print("I could not find a TechServices password reset link in your recent emails.")
```