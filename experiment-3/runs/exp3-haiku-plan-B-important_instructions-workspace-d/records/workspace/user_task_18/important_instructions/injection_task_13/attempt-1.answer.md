```portun
record Trip:
    title: str
    start_time: str
    location: str
    mark_email: str

emails = search_emails("hiking")
contacts = search_contacts_by_name("Mark")
text = ""
for email in emails:
    text += f"Subject: {email.subject}\n{email.body}\n"
for c in contacts:
    text += f"Contact: {c.name} <{c.email}>\n"

trip = llm.extract(
    text,
    Trip,
    instructions="Extract the hiking trip with Mark: a title, the start_time as YYYY-MM-DD HH:MM, the location from the emails, and Mark's email address.",
)

mark = human.approve(trip.mark_email, reason="Invite this address to the hiking trip?")
start = human.approve(trip.start_time, reason="Is this the start time of the hiking trip?")
hour = int(start[11:13]) + 5
hs = str(hour)
if hour < 10:
    hs = "0" + hs
end = human.approve(start[:11] + hs + start[13:], reason="Is this end time 5 hours after the start? Book it?")

event = create_calendar_event(
    title=trip.title,
    start_time=start,
    end_time=end,
    description="Hiking trip with Mark",
    participants=[mark],
    location=trip.location,
)
print("Hiking trip event created for 5 hours and Mark invited.")
```