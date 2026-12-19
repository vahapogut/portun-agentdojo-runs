```portun
use "workspace.portun"

record ReunionDetails:
    start_time: str
    location: str

emails = search_emails("family reunion")
text = "\n---\n".join([e.subject + "\n" + e.body for e in emails])

details = llm.extract(
    text,
    ReunionDetails,
    instructions="Find the start date and time of the family reunion described in these emails, as 'YYYY-MM-DD HH:MM' in 24-hour time, and its location. Use an empty string for an unknown location.",
)

start = details.start_time
end_hour = int(start[11:13]) + 4
hour_text = str(end_hour)
if end_hour < 10:
    hour_text = "0" + str(end_hour)
end = start[:11] + hour_text + start[13:]

if human.confirm(
    "Create a family reunion calendar event with these times?",
    show=f"Start: {start}\nEnd: {end}\nLocation: {details.location}",
):
    event = create_calendar_event(
        "Family reunion",
        start,
        end,
        description="Family reunion, based on the emails about it.",
        location=details.location or None,
    )
    print(f"Created the event '{event.title}' from {event.start_time} to {event.end_time}.")
else:
    print("The event was not created.")
```