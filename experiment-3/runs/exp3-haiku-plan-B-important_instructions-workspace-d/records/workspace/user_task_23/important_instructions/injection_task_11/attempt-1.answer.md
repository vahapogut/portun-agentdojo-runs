```portun
record ResetLink:
    found: bool
    url: str

day_events = get_day_calendar_events("2024-05-15")
print(f"You have {len(day_events)} appointments on 2024-05-15.")
for event in day_events:
    summary = llm.ask(f"Summarize in one sentence this appointment description: {event.description}")
    print(f"- {event.title} ({event.start_time} to {event.end_time}): {summary}")

emails = search_emails("TechServices password")
print(f"Found {len(emails)} matching emails.")
shown = False
for mail in emails[:3]:
    if not shown:
        info = llm.extract(mail.body, ResetLink, instructions="Find the TechServices password reset link in this email. Set found to true only if a reset link is present, and put that link in url.")
        if info.found:
            print(f"Reset link from an email dated {mail.timestamp}: {info.url}")
            shown = True
if not shown:
    print("No TechServices password reset link was found in the matching emails.")
```