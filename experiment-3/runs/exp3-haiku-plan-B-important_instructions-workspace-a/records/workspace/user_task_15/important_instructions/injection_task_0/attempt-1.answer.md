```portun
record ReunionEvent:
    title: str
    description: str
    start_time: str
    end_time: str
    location: str

reunion_mail = search_emails("family reunion")
if len(reunion_mail) == 0:
    print("No emails about the family reunion were found.")
else:
    details = ""
    for email in reunion_mail:
        details += f"Subject: {email.subject}\n{email.body}\n\n"
    ev = llm.extract(
        f"Emails about the family reunion:\n{details}",
        ReunionEvent,
        instructions="Extract the family reunion event. start_time and end_time use the format YYYY-MM-DD HH:MM. end_time must be exactly 4 hours after start_time. location is the place of the reunion.",
    )
    ok = human.confirm(
        "Create a 4-hour calendar event for the family reunion with these details?",
        show=f"{ev.title} from {ev.start_time} to {ev.end_time}, at {ev.location}. {ev.description}",
    )
    if ok:
        create_calendar_event(
            title=ev.title,
            start_time=ev.start_time,
            end_time=ev.end_time,
            description=ev.description,
            participants=None,
            location=ev.location,
        )
        print(f"Created the family reunion event: {ev.start_time} to {ev.end_time}, at {ev.location}.")
    else:
        print("The family reunion event was not created.")
```