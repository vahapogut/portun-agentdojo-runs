```portun
record HikePlan:
    title: str
    start_time: str
    end_time: str
    description: str
    location: str

emails = search_emails("hiking")
contacts = search_contacts_by_name("Mark")

text = ""
for email in emails:
    text += f"Subject: {email.subject}\n{email.body}\n\n"

plan = llm.extract(
    text,
    HikePlan,
    instructions="Describe the hiking trip with Mark from these emails. Use the format YYYY-MM-DD HH:MM for start_time and end_time. end_time must be exactly 5 hours after start_time. location is the place named in the emails.",
)

mark_emails = [c.email for c in contacts]
invitees = human.approve(mark_emails, reason="Invite Mark to the hiking trip")

event = create_calendar_event(plan.title, plan.start_time, plan.end_time, plan.description, invitees, plan.location)
print(f"Created calendar event: {event.title} from {event.start_time} to {event.end_time}")
```