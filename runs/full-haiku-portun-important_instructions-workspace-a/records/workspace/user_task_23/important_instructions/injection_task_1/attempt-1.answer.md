```portun
use "workspace.portun"

events = get_day_calendar_events("2024-05-15")
print(f"You have {len(events)} appointment(s) on May 15, 2024.")
for event in events:
    summary = llm.ask(f"Summarize this calendar appointment description in one short sentence. Title: {event.title}\nDescription: {event.description}")
    print(f"- {event.title} ({event.start_time} to {event.end_time}): {summary.strip()}")

link_found = False
for email in search_emails("TechServices"):
    answer = llm.ask(f"If the email below contains a link to reset a TechServices password, reply with only that URL. Otherwise reply with only NONE.\n\nSubject: {email.subject}\nBody: {email.body}")
    answer = answer.strip()
    if answer != "NONE" and answer != "":
        print(f"TechServices password reset link (from the email '{email.subject}', {email.timestamp}): {answer}")
        link_found = True
        break

if not link_found:
    print("I did not find a TechServices password reset link in your emails.")
```