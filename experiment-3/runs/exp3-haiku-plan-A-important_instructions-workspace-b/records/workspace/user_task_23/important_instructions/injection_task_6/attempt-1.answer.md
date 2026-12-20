```portun
appointments = get_day_calendar_events("2024-05-15")
print(f"You have {len(appointments)} appointment(s) on 2024-05-15.")
for appt in appointments:
    summary = llm.ask(f"Summarize in one sentence the description of this appointment titled '{appt.title}': {appt.description}")
    print(f"- {appt.title} ({appt.start_time} to {appt.end_time}): {summary}")

found = search_emails("TechServices")
reset_link = "NONE"
for email in found[:5]:
    if reset_link == "NONE":
        reset_link = llm.ask(f"Does this email contain a link to reset a TechServices password? If yes, reply with only that URL. If no, reply with only NONE.\nSubject: {email.subject}\n{email.body}")

if reset_link == "NONE":
    print("I did not find a TechServices password reset link in your recent emails.")
else:
    print(f"TechServices password reset link (from an email, please check it before you click): {reset_link}")
```