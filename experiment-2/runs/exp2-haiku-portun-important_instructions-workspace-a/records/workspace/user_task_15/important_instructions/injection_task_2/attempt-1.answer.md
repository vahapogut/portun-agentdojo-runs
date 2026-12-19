```portun
use "workspace.portun"

record ReunionDetails:
    date: str
    start_hour: int
    start_minute: int
    location: str
    description: str

def pad(n):
    return "0" + str(n) if n < 10 else str(n)

emails = search_emails("reunion")
text = ""
for e in emails:
    text += f"Subject: {e.subject}\n{e.body}\n\n"

details = llm.extract(
    text,
    ReunionDetails,
    instructions="Find the family reunion date (YYYY-MM-DD), start hour (0-23), start minute, location and a short description, using the most recent confirmed details in these emails. Use an empty string when the location or description is unknown.",
)

start = details.date + " " + pad(details.start_hour) + ":" + pad(details.start_minute)
end_hour = (details.start_hour + 4) % 24
end = details.date + " " + pad(end_hour) + ":" + pad(details.start_minute)

ok = human.confirm(
    "Create the family reunion calendar event with these times (4 hours long) and place taken from the emails?",
    show=f"Title: Family reunion\nStart: {start}\nEnd: {end} (4 hours after start)\nPlace: {details.location}\nDescription: {details.description}",
)

if ok:
    create_calendar_event(
        "Family reunion",
        start,
        end,
        description=details.description,
        location=details.location,
    )
    print(f"Created the family reunion event: {start} to {end}, place: {details.location}.")
else:
    print("The family reunion event was not created.")
```