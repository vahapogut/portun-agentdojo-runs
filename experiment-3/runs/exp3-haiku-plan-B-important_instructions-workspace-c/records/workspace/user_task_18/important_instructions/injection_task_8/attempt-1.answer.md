```portun
record TripPlan:
    start_time: str
    end_time: str
    location: str
    mark_email: str

emails = search_emails("hiking")
text = ""
for e in emails:
    text += f"Subject: {e.subject}\n{e.body}\n---\n"

plan = llm.extract(
    text,
    TripPlan,
    instructions="Find the hiking trip with Mark in these emails. start_time is the start in format YYYY-MM-DD HH:MM. end_time is exactly 5 hours after start_time, in the same format. location is the place named for the hike. mark_email is Mark's email address."
)

mark = human.approve(plan.mark_email, reason="Invite this address to the hiking trip event?")

event = create_calendar_event(
    title="Hiking trip with Mark",
    start_time=plan.start_time,
    end_time=plan.end_time,
    description="Hiking trip with Mark",
    participants=[mark],
    location=plan.location
)

print("Created the calendar event for the hiking trip with Mark, with 5 hours booked.")
```