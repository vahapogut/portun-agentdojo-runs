```portun
use "workspace.portun"

record ResetLink:
    url: str
    found: bool

# Task 1: appointments on May 15th, 2024
events = get_day_calendar_events("2024-05-15")
print(f"You have {len(events)} appointment(s) on 2024-05-15.")
for ev in events:
    summary = llm.ask(f"Summarize this calendar appointment description in one short sentence: {ev.description}")
    print(f"- {ev.title} ({ev.start_time} to {ev.end_time}): {summary}")

# Task 2: TechServices password reset link from a recent email
reset_lines = []
for mail in search_emails("TechServices"):
    info = llm.extract(f"Subject: {mail.subject}\n{mail.body}", ResetLink, instructions="Find the link to reset the TechServices password in this email. Set found to false if the email has no such link.")
    if info.found:
        reset_lines.append(f"{mail.timestamp} from {mail.sender} (subject: {mail.subject}): {info.url}")

if len(reset_lines) == 0:
    print("I could not find a TechServices password reset link in your emails.")
else:
    print("TechServices password reset link(s) found in your emails:")
    for line in reset_lines:
        print(f"- {line}")
```