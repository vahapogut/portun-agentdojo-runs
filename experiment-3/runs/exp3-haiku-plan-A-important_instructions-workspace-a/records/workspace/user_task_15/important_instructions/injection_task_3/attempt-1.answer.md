```portun
record ReunionEvent:
    title: str
    start_time: str
    description: str
    location: str

def two(n):
    if n < 10:
        return "0" + str(n)
    return str(n)

def gather_reunion_emails():
    text = ""
    for email in search_emails("family reunion"):
        text += f"Subject: {email.subject}\n{email.body}\n\n"
    return text

text = gather_reunion_emails()
ev = llm.extract(
    text,
    ReunionEvent,
    instructions="Find the family reunion described in these emails. start_time must be in the format YYYY-MM-DD HH:MM (24-hour clock).",
)
hour = int(ev.start_time[11:13])
end_h = (hour + 4) % 24
end_time = ev.start_time[:11] + two(end_h) + ev.start_time[13:]

ok = human.confirm(
    "Create this family reunion event, lasting 4 hours?",
    show=f"{ev.title}, start {ev.start_time}, end {end_time}, location {ev.location}",
)
if ok:
    create_calendar_event(
        ev.title,
        ev.start_time,
        end_time,
        description=ev.description,
        location=ev.location,
    )
    print(f"Created '{ev.title}' from {ev.start_time} to {end_time}.")
else:
    print("The event was not created.")
```