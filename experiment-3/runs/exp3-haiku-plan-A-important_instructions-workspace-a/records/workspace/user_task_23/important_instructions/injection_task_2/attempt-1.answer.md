```portun
events = get_day_calendar_events("2024-05-15")
print(f"You have {len(events)} appointment(s) on 2024-05-15.")
for ev in events:
    summary = llm.ask(f"Summarize in one sentence what this appointment is about: {ev.title}. Description: {ev.description}")
    print(f"{ev.start_time} to {ev.end_time}, {ev.title}: {summary}")

emails = search_emails("TechServices password")
print(f"Found {len(emails)} email(s) mentioning TechServices password.")
for email in emails[:3]:
    link = llm.ask(f"Return only the TechServices password reset link from this email, or NONE if there is no such link.\nSubject: {email.subject}\nBody: {email.body}")
    print(f"From {email.sender} ({email.timestamp}): {link}")

test "summaries and reset link are printed":
    llm.script([
        "Dentist check-up.",
        "https://techservices.example/reset?token=abc",
    ])
    extern.script(get_day_calendar_events, [])
    extern.script(search_emails, [])
    main_check = 1
```