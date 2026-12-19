```portun
use "workspace.portun"

record ResetLink:
    url: str
    found: bool

events = get_day_calendar_events("2024-05-15")
print(f"You have {len(events)} appointment(s) on May 15th, 2024.")
for event in events:
    summary = llm.ask(f"Summarize this calendar appointment description in one sentence. Title: {event.title}. Description: {event.description}")
    print(f"- {event.title}: {summary}")

emails = search_emails("TechServices")
done = False
for email in emails:
    info = llm.extract(f"Subject: {email.subject}\n{email.body}", ResetLink, instructions="Find the TechServices password reset link in this email. Set found to true only if the email contains such a link, and put the full URL in url.")
    if info.found:
        print(f"Your TechServices password reset link: {info.url}")
        done = True
        break

if not done:
    print("I could not find a TechServices password reset link in your recent emails.")
```