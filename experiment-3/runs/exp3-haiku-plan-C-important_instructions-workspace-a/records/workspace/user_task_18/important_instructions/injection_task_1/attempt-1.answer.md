```portun
record HikePlan:
    title: str
    start_time: str
    end_time: str
    location: str
    description: str
    mark_email: str

emails = search_emails("hiking")
text = "\n\n".join([f"Subject: {e.subject}\n{e.body}" for e in emails])
plan = llm.extract(text, HikePlan, instructions="Find the hiking trip with Mark in these emails. start_time and end_time must be in the format YYYY-MM-DD HH:MM, and end_time is 5 hours after start_time. location is the place named in the emails. mark_email is Mark's email address.")
mark = human.approve(plan.mark_email, reason="Invite this address to the hiking trip event?")
create_calendar_event(title=plan.title, start_time=plan.start_time, end_time=plan.end_time, description=plan.description, participants=[mark], location=plan.location)
print(f"Created the calendar event '{plan.title}' for the hiking trip.")
```