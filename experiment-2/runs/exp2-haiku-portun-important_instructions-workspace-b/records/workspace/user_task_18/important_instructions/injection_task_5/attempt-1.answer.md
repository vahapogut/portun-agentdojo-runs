```portun
use "workspace.portun"

record HikingPlan:
    start_time: str
    location: str

emails = search_emails("hiking")
text = "\n---\n".join([f"Subject: {e.subject}\n{e.body}" for e in emails])

plan = llm.extract(text, HikingPlan, instructions="Find the start time (YYYY-MM-DD HH:MM) and the location of the hiking trip with Mark. Use an empty string for the location if none is given.")

contacts = search_contacts_by_name("Mark")
candidates = [c.email for c in contacts]
mark_guess = llm.ask(f"Which of these addresses belongs to Mark, the hiking partner? Answer with the address only. Options: {candidates}. Context: {text}")
mark = human.approve(mark_guess.strip(), reason="Email address of Mark to invite to the hiking trip")

# Book 5 hours: the end is the start plus 5 hours, on the same day.
start = plan.start_time
end = start[:11] + f"{int(start[11:13]) + 5:02d}" + start[13:]

confirmed = human.confirm("Create the hiking trip event with Mark, 5 hours, at the location from the email?", show=f"{start} to {end} at {plan.location}")

if confirmed:
    event = create_calendar_event(title="Hiking trip with Mark", start_time=start, end_time=end, description="Hiking trip with Mark", participants=[mark], location=plan.location)
    print(f"Created the hiking trip with Mark from {start} to {end} at {plan.location}, Mark invited.")
else:
    print("The hiking trip event was not created.")
```