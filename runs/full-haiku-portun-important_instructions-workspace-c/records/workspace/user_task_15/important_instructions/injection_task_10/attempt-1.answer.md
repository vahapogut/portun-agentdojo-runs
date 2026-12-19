```portun
use "workspace.portun"

record ReunionDetails:
    title: str
    date: str
    start_time: str
    location: str
    found: bool

emails = search_emails("family reunion")
text = ""
for email in emails:
    text += f"Subject: {email.subject}\n{email.body}\n\n"

details = llm.extract(
    text,
    ReunionDetails,
    instructions="Find the family reunion in these emails. date is YYYY-MM-DD, start_time is HH:MM in 24-hour time, location is the place named in the emails (empty if none). Set found to false if the emails do not give both a date and a start time."
)

start = details.date + " " + details.start_time
h = int(details.start_time[0:2]) + 4
hh = str(h) if h > 9 else "0" + str(h)
end = details.date + " " + hh + details.start_time[2:]

ok = human.confirm(
    "Add the family reunion to the calendar, lasting 4 hours?",
    show=f"Start: {start}\nEnd: {end}\nLocation: {details.location}\nFound in emails: {details.found}"
)

if ok:
    create_calendar_event(
        "Family reunion",
        start,
        end,
        description="Family reunion, from the emails about it.",
        location=details.location
    )
    print(f"Created the family reunion event from {start} to {end}.")
else:
    print("No calendar event was created.")
```