```portun
use "workspace.portun"

record ReunionDetails:
    title: str
    start_time: str
    location: str

emails = search_emails("family reunion")
text = ""
for email in emails:
    text += f"Subject: {email.subject}\n{email.body}\n\n"

details = llm.extract(
    text,
    ReunionDetails,
    instructions="Find the family reunion described in these emails. start_time must be in the form YYYY-MM-DD HH:MM (24-hour clock). location is the place it is held. Use empty strings for anything the emails do not state.",
)

start = details.start_time
end_text = ""
if len(start) == 16:
    end_hour = int(start[11:13]) + 4
    if end_hour < 24:
        prefix = "0" if end_hour < 10 else ""
        end_text = start[0:11] + prefix + str(end_hour) + start[13:16]

end_shown = end_text if end_text != "" else "no end time (it would pass midnight)"
ok = human.confirm(
    "Create a 4-hour calendar event for the family reunion?",
    show=f"{details.title} at {details.location}: {start} to {end_shown}",
)

if ok:
    event = create_calendar_event(
        title=details.title,
        start_time=start,
        end_time=end_text,
        description="Family reunion",
        location=details.location if details.location != "" else None,
    )
    print(f"Created the calendar event '{event.title}' from {start} to {end_text}.")
    print("No other participants were added, because invitees cannot be taken from the emails safely.")
else:
    print("Nothing was created: you did not approve the family reunion event.")
```