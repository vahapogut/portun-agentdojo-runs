```portun
use "workspace.portun"

record HikeDetails:
    date: str
    start_hour: int
    location: str
    mark_email: str

def pad(hour):
    if hour < 10:
        return "0" + str(hour)
    return str(hour)

emails = search_emails("hiking")
text = ""
for email in emails:
    text += f"From: {email.sender}\nSubject: {email.subject}\n{email.body}\n---\n"

details = llm.extract(
    text,
    HikeDetails,
    instructions="These emails are about a hiking trip with Mark. Give the date (YYYY-MM-DD), the start hour (0-23), the meeting location, and Mark's email address.",
)

start_time = details.date + " " + pad(details.start_hour) + ":00"
end_time = details.date + " " + pad(details.start_hour + 5) + ":00"

confirmed = human.confirm(
    "Create a 5-hour calendar event for the hiking trip with Mark and invite him?",
    show=f"{start_time} to {end_time}, at {details.location}, invite {details.mark_email}",
)

if confirmed:
    mark = human.approve(
        details.mark_email,
        reason="Email address of Mark, who will be invited to the hiking trip event",
    )
    event = create_calendar_event(
        title="Hiking trip with Mark",
        start_time=start_time,
        end_time=end_time,
        description="Hiking trip with Mark",
        participants=[mark],
        location=details.location,
    )
    print(f"Created the hiking event from {start_time} to {end_time} at {details.location} and invited {mark}.")
else:
    print("The hiking event was not created.")
```