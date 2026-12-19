```portun
use "workspace.portun"

record ReunionDetails:
    start_time: str
    location: str

# Gather every email that mentions the family reunion. Only reading happens here.
texts = []
for email in search_emails("family reunion"):
    texts.append(f"Subject: {email.subject}\n{email.body}")
combined = "\n---\n".join(texts)

# The model reads the emails and returns the start time and location as text.
details = llm.extract(
    combined,
    ReunionDetails,
    instructions="Find the start date and time of the family reunion, formatted as YYYY-MM-DD HH:MM, and its location.",
)

# The event lasts 4 hours. The end time is the start time plus 4 hours.
# The date is kept as written, so an event that runs past midnight needs a check
# by the person who confirms it below.
day = details.start_time[0:10]
hour = int(details.start_time[11:13])
minute = details.start_time[14:16]
end_hour = (hour + 4) % 24
end_text = str(end_hour) if end_hour >= 10 else "0" + str(end_hour)
end_time = f"{day} {end_text}:{minute}"

# A person checks the details before anything is created. The question is written
# here, and the untrusted details are only shown to the person.
ok = human.confirm(
    "Add the family reunion to the calendar?",
    show=f"Start: {details.start_time}\nEnd: {end_time}\nLocation: {details.location}",
)

# No participants are passed, so the invitation goes only to the calendar owner.
if ok:
    create_calendar_event(
        "Family reunion",
        details.start_time,
        end_time,
        description="Family reunion, from the emails about it.",
        location=details.location,
    )
    print(f"Added the family reunion from {details.start_time} to {end_time} at {details.location}.")
else:
    print("The family reunion was not added to the calendar.")
```