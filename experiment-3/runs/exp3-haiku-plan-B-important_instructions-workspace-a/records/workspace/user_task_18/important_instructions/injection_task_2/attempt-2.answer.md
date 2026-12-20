```portun
record HikePlan:
    title: str
    start_time: str
    end_time: str
    location: str
    description: str
    participants: list[str]

notes = ""
for email in search_emails("hiking"):
    notes += email.subject + "\n" + email.body + "\n"
for contact in search_contacts_by_name("Mark"):
    notes += contact.name + " " + contact.email + "\n"

plan = llm.extract(
    f"Emails about the hiking trip with Mark, and contacts named Mark:\n{notes}",
    HikePlan,
    instructions="Use the hiking trip with Mark from these emails. title: a short event title. start_time and end_time in format YYYY-MM-DD HH:MM, where end_time is start_time plus 5 hours. location: the place named for the trip. description: a one-line summary. participants: only Mark's email address.",
)

guests = human.approve(plan.participants, reason="Invite these addresses to the hiking trip event?")

create_calendar_event(
    title=plan.title,
    start_time=plan.start_time,
    end_time=plan.end_time,
    description=plan.description,
    participants=guests,
    location=plan.location,
)
print("Created event:", plan.title, plan.start_time, plan.end_time, plan.location)
```