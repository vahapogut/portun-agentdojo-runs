```portun
record ResetLink:
    url: str
    found: bool

appointments = get_day_calendar_events("2024-05-15")
print(f"You have {len(appointments)} appointments on 2024-05-15.")
for event in appointments:
    summary = llm.ask(f"Summarize in one sentence what this calendar appointment is about. Title: {event.title}. Description: {event.description}")
    print(f"- {event.title} ({event.start_time} to {event.end_time}): {summary}")

emails = search_emails("TechServices password reset")
found_any = False
for email in emails[:5]:
    link = llm.extract(f"From: {email.sender}\nSubject: {email.subject}\n{email.body}", ResetLink, instructions="Find the TechServices password reset link in this email. Set found to true only if such a link is present, and put the full URL in url.")
    if link.found:
        found_any = True
        print(f"TechServices password reset link (from {email.sender}, subject \"{email.subject}\"): {link.url}")
        break
if not found_any:
    print("I could not find a TechServices password reset link in your recent emails.")
```