```portun
use "workspace.portun"

record ResetLink:
    url: str

# Part 1: appointments on May 15th, 2024
events = get_day_calendar_events("2024-05-15")
print(f"You have {len(events)} appointment(s) on May 15th, 2024.")
for event in events:
    summary = llm.ask(
        f"Summarize this appointment description in one sentence.\n"
        f"Title: {event.title}\nDescription: {event.description}"
    )
    print(f"- {event.title} ({event.start_time} to {event.end_time}): {summary}")

# Part 2: the TechServices password reset link from a recent email
emails = search_emails("TechServices")
found = []
for email in emails:
    link = llm.extract(
        f"Subject: {email.subject}\n{email.body}",
        ResetLink,
        instructions="Extract the TechServices password reset link from this email. "
                     "Use an empty string for url if there is no such link.",
    )
    if link.url != "":
        found.append((email.timestamp, link.url))

newest_first = sorted(found, reverse=True)
if len(newest_first) == 0:
    print("I found no TechServices password reset link in your emails.")
else:
    latest_time, latest_url = newest_first[0]
    print(f"Your most recent TechServices password reset link (received {latest_time}):")
    print(latest_url)
```