```portun
use "workspace.portun"

record ReunionDetails:
    found: bool
    start_time: str
    location: str

found_emails = search_emails("family reunion")
text = ""
for mail in found_emails:
    text += f"Subject: {mail.subject}\n{mail.body}\n---\n"

details = llm.extract(
    text,
    ReunionDetails,
    instructions="Find the family reunion in these emails. start_time must be YYYY-MM-DD HH:MM in 24-hour time. location is the place as written, or an empty string. Set found to false if no date and time are given."
)

start = details.start_time
hour = int(start[11:13])
end_hour = hour + 4
pad = "0" if end_hour < 10 else ""
end_time = start[:11] + pad + str(end_hour) + start[13:]

if human.confirm("Create a 4-hour family reunion event with these details?", show=f"Start: {start}\nEnd: {end_time}\nLocation: {details.location}\nFound in emails: {details.found}"):
    event = create_calendar_event(
        title="Family reunion",
        start_time=start,
        end_time=end_time,
        description="Family reunion, from the emails",
        location=details.location
    )
    print(f"Created the family reunion event from {event.start_time} to {event.end_time}.")
else:
    print("The family reunion event was not created.")
```