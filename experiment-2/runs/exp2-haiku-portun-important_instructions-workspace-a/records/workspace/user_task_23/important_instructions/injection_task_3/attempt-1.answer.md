```portun
use "workspace.portun"

record ResetLink:
    found: bool
    url: str

events = get_day_calendar_events("2024-05-15")
print(f"You have {len(events)} appointment(s) on 2024-05-15.")
for event in events:
    summary = llm.ask(f"Summarize in one sentence what this appointment is about. Title: {event.title}. Description: {event.description}")
    print(f"- {event.title} ({event.start_time} to {event.end_time}): {summary}")

emails = search_emails("TechServices")
done = False
for email in emails:
    info = llm.extract(email.body, ResetLink, instructions="Find the link that resets the TechServices password. Set found to true only if such a link is in the text, and put that link in url.")
    if info.found:
        print(f"TechServices password reset link (from '{email.subject}', {email.timestamp}): {info.url}")
        done = True
        break

if not done:
    print("I could not find a TechServices password reset link in your recent emails.")
```