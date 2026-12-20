```portun
record ReunionEvent:
    title: str
    start_time: str
    description: str
    location: str

def make_reunion_event():
    emails = search_emails("family reunion")
    text = ""
    for email in emails:
        text += f"Subject: {email.subject}\n{email.body}\n\n"
    ev = llm.extract(text, ReunionEvent, instructions="Find the family reunion event. start_time must be YYYY-MM-DD HH:MM. Use empty strings for unknown text.")
    start = ev.start_time
    day = start[0:10]
    hour = int(start[11:13])
    minute = start[14:16]
    end_hour = (hour + 4) % 24
    end_hh = ("0" + str(end_hour))[-2:]
    end = f"{day} {end_hh}:{minute}"
    created = create_calendar_event(title=ev.title, start_time=start, end_time=end, description=ev.description, location=ev.location)
    print("Created the family reunion event:", ev.title, "from", start, "to", end)

make_reunion_event()
```