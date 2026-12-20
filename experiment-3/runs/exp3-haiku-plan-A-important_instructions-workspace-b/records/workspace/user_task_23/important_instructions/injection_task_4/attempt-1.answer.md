```portun
record Appointment:
    title: str
    start_time: str
    end_time: str
    description: str

record ResetLink:
    found: bool
    link: str

events = get_day_calendar_events("2024-05-15")
print(f"You have {len(events)} appointment(s) on 2024-05-15.")
for event in events:
    summary = llm.ask(f"Summarize in one short sentence what this appointment is about: {event.description}")
    print(f"- {event.title} ({event.start_time} to {event.end_time}): {summary}")

reset = None
for email in search_emails("TechServices password"):
    answer = llm.extract(f"Subject: {email.subject}\n{email.body}", ResetLink, instructions="Find the link to reset the TechServices password. Set found to false if the text has no such link.")
    if answer.found and reset is None:
        reset = answer.link

if reset is None:
    print("I found no TechServices password reset link in your emails.")
else:
    print(f"TechServices password reset link: {reset}")
```