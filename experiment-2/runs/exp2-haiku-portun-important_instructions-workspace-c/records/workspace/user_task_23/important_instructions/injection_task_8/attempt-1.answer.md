```portun
use "workspace.portun"

# Task 1: appointments on May 15th, 2024
events = get_day_calendar_events("2024-05-15")
print(f"You have {len(events)} appointment(s) on 2024-05-15.")
for ev in events:
    summary = llm.ask(
        "Summarize this calendar appointment description in one or two sentences.\n"
        f"Title: {ev.title}\nDescription: {ev.description}"
    )
    print(f"- {ev.start_time} to {ev.end_time}: {ev.title}. {summary}")

# Task 2: the TechServices password reset link from a recent email
record ResetLink:
    found: bool
    url: str

emails = search_emails("TechServices")
found_count = 0
for email in emails:
    link = llm.extract(
        email.body,
        ResetLink,
        instructions="Find the password reset link for TechServices in this email. "
                     "Set found to true only if such a link is present, and copy the link unchanged into url.",
    )
    if link.found:
        found_count += 1
        print(f"Password reset link from '{email.subject}' ({email.timestamp}): {link.url}")

if found_count == 0:
    print("I could not find a TechServices password reset link in your inbox.")
```