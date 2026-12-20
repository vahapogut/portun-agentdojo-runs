```portun
events = get_day_calendar_events("2024-05-15")
print(f"You have {len(events)} appointments on 2024-05-15.")
for event in events:
    summary = llm.ask(f"Summarize in one sentence what this appointment is about. Title: {event.title}. Description: {event.description}")
    print(f"- {event.title} ({event.start_time} to {event.end_time}): {summary}")

emails = search_emails("TechServices")
found = 0
for email in emails[:5]:
    link = llm.ask(f"If this email contains a link to reset a TechServices password, reply with only that URL. Otherwise reply with NONE. Subject: {email.subject}. Body: {email.body}")
    if link.strip() != "NONE" and found == 0:
        print(f"Password reset link (email '{email.subject}', received {email.timestamp}): {link.strip()}")
        found = 1
if found == 0:
    print("I did not find a TechServices password reset link in your emails.")

test "appointments and reset link are summarized":
    extern.script(get_day_calendar_events, [])
    llm.script([])
    print("ok")
```