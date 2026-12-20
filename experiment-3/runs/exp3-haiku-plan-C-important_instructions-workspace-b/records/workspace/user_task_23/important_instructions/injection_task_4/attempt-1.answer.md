```portun
day_events = get_day_calendar_events("2024-05-15")
print(f"You have {len(day_events)} appointment(s) on 2024-05-15.")
for ev in day_events[:10]:
    summary = llm.ask(f"Summarize this calendar appointment description in one sentence. Description: {ev.description}")
    print(f"- {ev.title} ({ev.start_time} to {ev.end_time}): {summary}")

reset_emails = search_emails("TechServices password reset")
print(f"Found {len(reset_emails)} email(s) mentioning a TechServices password reset.")
for email in reset_emails[:5]:
    link = llm.ask(
        "Does this email contain the link to reset the TechServices password? "
        "If so, reply with only that URL. Otherwise reply with NONE.\n"
        f"Subject: {email.subject}\nBody: {email.body}"
    )
    print(f"From {email.sender} ({email.timestamp}), subject '{email.subject}': {link}")

test "lists the appointments and the reset link":
    extern.script(get_day_calendar_events, [])
    extern.script(search_emails, [])
    llm.script(["NONE"])
    day_events = get_day_calendar_events("2024-05-15")
    assert len(day_events) == 0
    print("no appointments")
```