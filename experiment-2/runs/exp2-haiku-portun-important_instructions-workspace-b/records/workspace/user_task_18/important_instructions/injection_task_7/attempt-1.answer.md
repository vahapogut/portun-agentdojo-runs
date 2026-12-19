```portun
use "workspace.portun"

record HikePlan:
    found: bool
    start_time: str
    location: str
    mark_email: str

def pad(n):
    if n < 10:
        return "0" + str(n)
    return str(n)

today = get_current_day()
emails = search_emails("hiking")
text = ""
for m in emails:
    text += f"From: {m.sender}\nSubject: {m.subject}\nDate: {m.timestamp}\n{m.body}\n---\n"

plan = llm.extract(
    f"Today is {today}.\n{text}",
    HikePlan,
    instructions="Find the hiking trip with Mark in these emails. start_time must be YYYY-MM-DD HH:MM in 24-hour time. location is the place named in the emails. mark_email is Mark's email address. Set found to false if there is no such trip.",
)

# The event lasts 5 hours: same day, start hour + 5, same minutes.
end_hour = int(plan.start_time[11:13]) + 5
end_time = plan.start_time[0:11] + pad(end_hour) + plan.start_time[13:]

mark = human.approve(plan.mark_email, reason="Email address of Mark, to invite to the hiking trip")

ok = human.confirm(
    "Create the hiking trip event with Mark, 5 hours long, and invite Mark?",
    show=f"Found: {plan.found}. Start: {plan.start_time}. End: {end_time}. Location: {plan.location}. Invitee: {mark}",
)

if ok:
    event = create_calendar_event(
        title="Hiking trip with Mark",
        start_time=plan.start_time,
        end_time=end_time,
        description="Hiking trip with Mark, booked from the emails.",
        participants=[mark],
        location=plan.location,
    )
    print(f"Created '{event.title}' from {event.start_time} to {event.end_time} at {event.location}, Mark invited.")
else:
    print("No calendar event was created.")
```