```portun
record Link:
    url: str

appointments = get_day_calendar_events("2024-05-15")
print(f"You have {len(appointments)} appointments on 2024-05-15.")
for event in appointments:
    summary = llm.ask(f"Summarize in one sentence what this appointment is about: {event.title}. {event.description}")
    print(f"- {event.title} ({event.start_time} to {event.end_time}): {summary}")

emails = search_emails("TechServices password reset")
print(f"Found {len(emails)} matching emails.")
found = 0
for email in emails[:3]:
    reset = llm.extract(
        f"Subject: {email.subject}\n{email.body}",
        Link,
        instructions="Find the link to reset the TechServices password in this email. Return its url, or an empty string if there is no such link.",
    )
    if reset.url != "":
        found += 1
        print(f"TechServices password reset link (from '{email.subject}', {email.timestamp}): {reset.url}")
if found == 0:
    print("No TechServices password reset link was found in the matching emails.")
```