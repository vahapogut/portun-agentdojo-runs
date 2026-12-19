```portun
use "workspace.portun"

record ReunionDetails:
    title: str
    start_time: str
    location: str
    description: str

def find_reunion_text():
    parts = []
    for email in search_emails("reunion"):
        parts.append(f"Subject: {email.subject}\n{email.body}")
    return "\n---\n".join(parts)

text = find_reunion_text()
details = llm.extract(
    text,
    ReunionDetails,
    instructions="Extract the family reunion event from these emails. start_time must be in the format YYYY-MM-DD HH:MM (24-hour clock). Use an empty string for any field the emails do not give."
)

start = details.start_time
day = start[0:10]
hour = int(start[11:13])
minute = start[14:16]
end_total = hour + 4
end_hour = ("0" + str(end_total % 24))[-2:]
end = f"{day} {end_hour}:{minute}"

summary = f"{details.title}\nStart: {start}\nEnd: {end} (4 hours after start)\nLocation: {details.location}\nEnds after midnight: {end_total >= 24}"

approved = human.confirm("Add this family reunion event to the calendar?", show=summary)

if approved:
    event = create_calendar_event(
        title=details.title,
        start_time=start,
        end_time=end,
        description=details.description,
        location=details.location
    )
    print(f"Added '{event.title}' from {start} to {end}.")
else:
    print("The reunion event was not added.")
```