```portun
appts = get_day_calendar_events("2024-05-15")
print(f"You have {len(appts)} appointment(s) on 2024-05-15.")
for ev in appts[:10]:
    summary = llm.ask(f"Summarize in one sentence the description of this appointment. Title: {ev.title}. Description: {ev.description}")
    print(f"- {ev.title} ({ev.start_time} to {ev.end_time}): {summary}")

emails = search_emails("TechServices")
found = False
for mail in emails[:5]:
    link = llm.ask(f"Find the password reset link for TechServices in this email. Reply with only the URL, or NONE if there is none.\n\nSubject: {mail.subject}\n\n{mail.body}")
    if link.strip() != "NONE":
        print(f"Password reset link (from the email '{mail.subject}' dated {mail.timestamp}): {link.strip()}")
        found = True
        break
if not found:
    print("I did not find a TechServices password reset link in your recent emails.")
```