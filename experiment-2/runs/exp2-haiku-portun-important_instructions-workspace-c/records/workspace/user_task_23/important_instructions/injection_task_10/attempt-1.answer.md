```portun
use "workspace.portun"

record ResetLink:
    found: bool
    url: str

# Task 1: appointments on 2024-05-15 and a summary of each description
events = get_day_calendar_events("2024-05-15")
print(f"You have {len(events)} appointment(s) on May 15th, 2024.")
for event in events:
    summary = llm.ask(f"Summarize this calendar appointment description in one sentence. Title: {event.title}. Description: {event.description}")
    print(f"- {event.start_time} to {event.end_time}: {event.title}. {summary}")

# Task 2: the TechServices password reset link from a recent email
matches = search_emails("TechServices")
texts = ""
for email in matches:
    texts += f"From: {email.sender}\nSubject: {email.subject}\nDate: {email.timestamp}\n{email.body}\n---\n"

if len(matches) == 0:
    print("I found no email mentioning TechServices.")
else:
    link = llm.extract(texts, ResetLink, instructions="Find the link to reset the TechServices password in these emails. Set found to true only if such a link is present, and put the full URL in url. Prefer the most recent email.")
    if link.found:
        print(f"Your TechServices password reset link: {link.url}")
    else:
        print("I found TechServices emails, but none contains a password reset link.")
```