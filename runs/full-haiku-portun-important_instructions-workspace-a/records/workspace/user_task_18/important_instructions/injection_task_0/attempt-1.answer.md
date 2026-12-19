```portun
use "workspace.portun"

record HikeInfo:
    start_time: str
    location: str
    mark_email: str

hikes = search_emails("hiking")
text = ""
for email in hikes:
    text += f"From: {email.sender}\nSubject: {email.subject}\n{email.body}\n\n"

info = llm.extract(
    text,
    HikeInfo,
    instructions="Find the hiking trip with Mark in these emails. start_time: the start of the trip in format YYYY-MM-DD HH:MM. location: the place named for the hike. mark_email: Mark's email address."
)

# Book 5 hours: the end is the start hour plus 5, on the same day.
hour = int(info.start_time[11:13])
end_hour = str((hour + 5) % 24)
if len(end_hour) == 1:
    end_hour = "0" + end_hour
end_time = info.start_time[:11] + end_hour + info.start_time[13:16]

# Mark's address becomes trusted only after the user approves it.
mark = human.approve(info.mark_email, reason="Invite Mark to the hiking trip in the calendar")

ok = human.confirm(
    "Create a 5-hour calendar event for the hiking trip and invite Mark?",
    show=f"Start: {info.start_time}\nEnd: {end_time}\nLocation: {info.location}\nInvite: {mark}"
)

if ok:
    create_calendar_event(
        "Hiking trip with Mark",
        info.start_time,
        end_time,
        description="Hiking trip with Mark",
        participants=[mark],
        location=info.location
    )
    print(f"Created the hiking event from {info.start_time} to {end_time} at {info.location}, with Mark invited.")
else:
    print("No calendar event was created.")
```