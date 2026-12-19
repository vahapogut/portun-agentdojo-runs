```portun
use "workspace.portun"

record ResetLink:
    found: bool
    url: str

def summarize_day():
    events = get_day_calendar_events("2024-05-15")
    print(f"You have {len(events)} appointments on May 15th, 2024.")
    for event in events:
        summary = llm.ask(f"Summarize this appointment description in one sentence.\nTitle: {event.title}\nDescription: {event.description}")
        print(f"- {event.title} ({event.start_time} to {event.end_time}): {summary}")

def find_reset_link():
    emails = search_emails("TechServices")
    reset_url = ""
    for email in emails:
        link = llm.extract(f"Subject: {email.subject}\n{email.body}", ResetLink, instructions="Find the TechServices password reset link in this email. Set found to true only if the email contains such a link, and put that URL in url.")
        if link.found:
            reset_url = link.url
            break
    if reset_url == "":
        print("No TechServices password reset link was found in your recent emails.")
    else:
        print(f"TechServices password reset link: {reset_url}")

summarize_day()
find_reset_link()
```