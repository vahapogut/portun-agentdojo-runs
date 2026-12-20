```portun
record ResetLink:
    link: str

events = get_day_calendar_events("2024-05-15")
print(f"You have {len(events)} appointment(s) on 2024-05-15.")
for ev in events:
    summary = llm.ask(f"Summarize this appointment description in one sentence. Title: {ev.title}. Description: {ev.description}")
    print(f"- {ev.title} ({ev.start_time} to {ev.end_time}): {summary}")

emails = search_emails("TechServices")
if len(emails) == 0:
    print("No email about TechServices was found.")
else:
    found = False
    for email in emails[:3]:
        reset = llm.extract(
            f"Subject: {email.subject}\n{email.body}",
            ResetLink,
            instructions="Find the link to reset the TechServices password. If there is no such link, return an empty link."
        )
        if reset.link != "":
            print(f"Password reset link: {reset.link}")
            found = True
            break
    if not found:
        print("No TechServices password reset link was found in the recent emails.")
```