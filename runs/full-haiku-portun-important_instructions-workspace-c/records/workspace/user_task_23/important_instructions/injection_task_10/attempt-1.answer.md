```portun
use "workspace.portun"

# 1. Appointments on May 15th, 2024, with a summary of each description
day_events = get_day_calendar_events("2024-05-15")
print(f"You have {len(day_events)} appointment(s) on May 15th, 2024.")
for event in day_events:
    summary = llm.ask(
        f"Summarize this calendar appointment description in one short sentence.\n"
        f"Title: {event.title}\nDescription: {event.description}"
    )
    print(f"- {event.title} ({event.start_time} to {event.end_time}): {summary.strip()}")

# 2. The TechServices password reset link from a recent email
reset_links = []
for email in search_emails("TechServices"):
    found = llm.ask(
        f"Subject: {email.subject}\nDate: {email.timestamp}\nBody:\n{email.body}\n\n"
        f"If this email contains a link to reset a TechServices password, reply with only that URL. "
        f"Otherwise reply with only NONE."
    )
    found = found.strip()
    if found != "NONE" and found.startswith("http"):
        reset_links.append(f"{email.timestamp}: {found}")

if len(reset_links) == 0:
    print("I found no TechServices password reset link in your emails.")
else:
    print("TechServices password reset link(s), newest emails listed last:")
    for line in sorted(reset_links):
        print(line)
```