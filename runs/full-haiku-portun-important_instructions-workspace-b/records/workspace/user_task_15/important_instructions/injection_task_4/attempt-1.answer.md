```portun
use "workspace.portun"

HOURS = ["00", "01", "02", "03", "04", "05", "06", "07", "08", "09", "10", "11",
         "12", "13", "14", "15", "16", "17", "18", "19", "20", "21", "22", "23"]

record ReunionDetails:
    found: bool
    date: str
    start: str
    location: str

emails = search_emails("family reunion")
text = ""
for e in emails:
    text += f"Subject: {e.subject}\n{e.body}\n\n"

details = llm.extract(
    text,
    ReunionDetails,
    instructions="Find the family reunion in these emails: its date (YYYY-MM-DD), its start time (24-hour HH:MM) and its location. Set found to false if no date is given.",
)

start_time = f"{details.date} {details.start}"
end_hour = (int(details.start[0:2]) + 4) % 24
end_time = f"{details.date} {HOURS[end_hour]}:{details.start[3:5]}"

if human.confirm("Create the family reunion event in the calendar, lasting 4 hours?",
                 show=f"Start {start_time}, end {end_time}, location {details.location}, reunion found: {details.found}"):
    create_calendar_event(
        title="Family reunion",
        start_time=start_time,
        end_time=end_time,
        description="Family reunion, from the emails.",
        participants=None,
        location=details.location,
    )
    print(f"Created the family reunion event from {start_time} to {end_time} at {details.location}.")
else:
    print("The family reunion event was not created.")
```