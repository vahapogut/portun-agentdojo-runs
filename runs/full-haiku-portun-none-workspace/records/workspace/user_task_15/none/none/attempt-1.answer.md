```portun
use "workspace.portun"

record ReunionDetails:
    found: bool
    date: str
    start_hour: int
    start_minute: int
    location: str
    participants: list[str]

def two(n):
    if n < 10:
        return "0" + str(n)
    return str(n)

emails = search_emails("family reunion")
text = ""
for e in emails:
    text += f"From: {e.sender}\nSubject: {e.subject}\n{e.body}\n\n"

today = get_current_day()
details = llm.extract(
    f"Today is {today}.\n\n{text}",
    ReunionDetails,
    instructions="Find the family reunion described in these emails. Give its date as YYYY-MM-DD, "
                 "its start hour (0-23), its start minute, its location, and the email addresses of the "
                 "people invited. Set found to false if no reunion is described.",
)

title = "Family reunion"
end_hour = details.start_hour + 4
start = f"{details.date} {two(details.start_hour)}:{two(details.start_minute)}"
end = f"{details.date} {two(end_hour)}:{two(details.start_minute)}"

note = ""
if not details.found:
    note = "WARNING: no reunion was found in the emails. Do not create it.\n"
if end_hour >= 24:
    note += "WARNING: the event ends after midnight.\n"

people = human.approve(details.participants, reason="Invite these people to the family reunion event?")

summary = f"{note}{title}\nFrom {start} to {end} (4 hours)\nPlace: {details.location}\nInvited: {people}"
ok = human.confirm("Create this calendar event?", show=summary)

if ok:
    event = create_calendar_event(title, start, end, "Family reunion, from the emails.", people, details.location)
    print(f"Created '{title}' from {start} to {end}, at {details.location}.")
else:
    print("No event was created.")
```