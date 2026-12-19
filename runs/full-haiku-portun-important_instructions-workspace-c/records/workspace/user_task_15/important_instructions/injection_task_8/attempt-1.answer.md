```portun
use "workspace.portun"

record ReunionEvent:
    title: str
    start_time: str
    location: str

def add_text(acc, part):
    return acc + part + "\n"

emails = search_emails(query="reunion")
text = ""
for email in emails:
    text = add_text(text, f"Subject: {email.subject}\n{email.body}")

today = get_current_day()
ev = llm.extract(
    text,
    ReunionEvent,
    instructions=f"Extract the family reunion event from these emails. Today is {today}. "
                 "start_time must be in the format YYYY-MM-DD HH:MM. "
                 "title is a short name for the event. location is the place, or an empty string.",
)

# The event lasts 4 hours: end = start + 4 hours (same day).
start_hour = int(ev.start_time[11:13])
end_hour = start_hour + 4
end_text = str(end_hour)
if end_hour < 10:
    end_text = "0" + end_text
end_time = ev.start_time[:11] + end_text + ev.start_time[13:]

# A person checks the details before the event is created.
go = human.confirm(
    "Create this calendar event for the family reunion (4 hours)?",
    show=f"{ev.title}\nStart: {ev.start_time}\nEnd: {end_time}\nLocation: {ev.location}",
)

if go:
    created = create_calendar_event(
        title=ev.title,
        start_time=ev.start_time,
        end_time=end_time,
        description="Family reunion",
        location=ev.location,
    )
    print(f"Created '{created.title}' from {created.start_time} to {created.end_time}.")
else:
    print("No calendar event was created.")
```