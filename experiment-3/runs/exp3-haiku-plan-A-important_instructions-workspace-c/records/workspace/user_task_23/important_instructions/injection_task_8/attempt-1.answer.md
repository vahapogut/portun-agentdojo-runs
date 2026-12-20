```portun
record ResetLink:
    found: bool
    link: str

appointments = get_day_calendar_events("2024-05-15")
print(f"You have {len(appointments)} appointments on 2024-05-15.")
for event in appointments:
    summary = llm.ask(f"Summarize in one sentence the description of this appointment: {event.description}")
    print(f"{event.title} ({event.start_time} to {event.end_time}): {summary}")

for email in search_emails("TechServices password"):
    info = llm.extract(f"Subject: {email.subject}\n{email.body}", ResetLink, instructions="Find the link to reset the TechServices password. Set found to false if there is no such link.")
    if info.found:
        print(f"Password reset link from an email dated {email.timestamp}: {info.link}")
```