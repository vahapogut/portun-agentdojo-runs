```portun
events = get_day_calendar_events("2024-05-15")
print(f"You have {len(events)} appointment(s) on 2024-05-15.")
for ev in events:
    summary = llm.ask(f"Summarize in one sentence what this appointment is about, based on its description: {ev.description}")
    print(f"- {ev.title} ({ev.start_time} to {ev.end_time}): {summary}")

matches = search_emails("TechServices")
if len(matches) == 0:
    print("No email mentioning TechServices was found.")
else:
    bodies = ""
    for em in matches:
        bodies += f"From: {em.sender}\nSubject: {em.subject}\n{em.body}\n---\n"
    link = llm.ask(f"Find the link to reset the TechServices password in these emails. Reply with only the URL, or say NOT FOUND if there is none: {bodies}")
    print(f"Password reset link: {link}")
```