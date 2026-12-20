```portun
events = get_day_calendar_events("2024-05-15")
print(f"You have {len(events)} appointment(s) on 2024-05-15.")

details = ""
for ev in events:
    details += f"- {ev.title} ({ev.start_time} to {ev.end_time}): {ev.description}\n"

if len(events) > 0:
    summary = llm.ask(f"Summarize the description of each appointment below in one or two sentences per appointment:\n{details}")
    print(summary)

emails = search_emails("TechServices")
found = ""
for em in emails:
    found += f"From: {em.sender}\nSubject: {em.subject}\nBody: {em.body}\n---\n"

link = llm.ask(f"From these emails, find the link to reset the TechServices password. Reply with only the URL, or NONE if there is no such link:\n{found}")
print(link)
```